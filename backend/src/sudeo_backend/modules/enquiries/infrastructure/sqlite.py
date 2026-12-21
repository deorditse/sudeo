import hashlib
import json
import os
import sqlite3
import stat
import uuid
from contextlib import contextmanager
from pathlib import Path

from sudeo_backend.modules.enquiries.application.ports import (
    Accepted,
    IdempotencyConflict,
    OutboxFull,
    OutboxJob,
    RateLimited,
    StorageUnavailable,
)
from sudeo_backend.modules.enquiries.domain.enquiry import Enquiry


class SqliteStore:
    def __init__(self, path: Path, capacity: int = 1000):
        self.path = Path(path)
        self.capacity = capacity
        self.path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        fd = os.open(self.path, os.O_CREAT | os.O_RDWR | os.O_NOFOLLOW, 0o600)
        try:
            mode = os.fstat(fd).st_mode
            if not stat.S_ISREG(mode) or stat.S_IMODE(mode) & 0o077:
                raise ValueError("Database permissions must protect customer data")
        finally:
            os.close(fd)
        with self.connection() as db:
            db.execute("PRAGMA journal_mode=WAL")
            db.executescript("""
                CREATE TABLE IF NOT EXISTS enquiries (
                    id TEXT PRIMARY KEY, idem TEXT NOT NULL UNIQUE,
                    fingerprint TEXT NOT NULL, payload TEXT NOT NULL, created REAL NOT NULL
                );
                CREATE TABLE IF NOT EXISTS outbox (
                    id TEXT PRIMARY KEY REFERENCES enquiries(id), state TEXT NOT NULL,
                    attempts INTEGER NOT NULL DEFAULT 0, available REAL NOT NULL,
                    lease_until REAL, lease_token TEXT, error_code TEXT
                );
                CREATE INDEX IF NOT EXISTS outbox_available ON outbox(state, available);
                CREATE TABLE IF NOT EXISTS rate_events (client TEXT NOT NULL, created REAL NOT NULL);
                CREATE INDEX IF NOT EXISTS rate_client_time ON rate_events(client, created);
            """)

    @contextmanager
    def connection(self):
        db = None
        try:
            db = sqlite3.connect(
                self.path.absolute().as_uri() + "?mode=rw",
                uri=True,
                timeout=5,
                isolation_level=None,
            )
            db.row_factory = sqlite3.Row
            db.execute("PRAGMA foreign_keys=ON")
            db.execute("PRAGMA synchronous=FULL")
            yield db
        except sqlite3.Error:
            raise StorageUnavailable("Enquiry storage unavailable") from None
        finally:
            if db is not None:
                db.close()

    def accept(self, enquiry: Enquiry, key: str, client: str, now: float) -> Accepted:
        payload = json.dumps(enquiry.to_mapping(), ensure_ascii=False, sort_keys=True)
        fingerprint = hashlib.sha256(payload.encode()).hexdigest()
        with self.connection() as db:
            db.execute("BEGIN IMMEDIATE")
            try:
                previous = db.execute(
                    "SELECT id, fingerprint FROM enquiries WHERE idem=?", (key,)
                ).fetchone()
                if previous:
                    if previous["fingerprint"] != fingerprint:
                        raise IdempotencyConflict()
                    db.commit()
                    return Accepted(previous["id"])
                client_key = hashlib.sha256(client.encode()).hexdigest()
                db.execute("DELETE FROM rate_events WHERE created <= ?", (now - 60,))
                count = db.execute(
                    "SELECT count(*) FROM rate_events WHERE client=? AND created>?",
                    (client_key, now - 60),
                ).fetchone()[0]
                if count >= 5:
                    raise RateLimited()
                if (
                    db.execute("SELECT count(*) FROM outbox WHERE state!='sent'").fetchone()[0]
                    >= self.capacity
                ):
                    raise OutboxFull()
                identifier = str(uuid.uuid4())
                db.execute(
                    "INSERT INTO enquiries VALUES (?, ?, ?, ?, ?)",
                    (identifier, key, fingerprint, payload, now),
                )
                db.execute(
                    "INSERT INTO outbox (id, state, available) VALUES (?, 'pending', ?)",
                    (identifier, now),
                )
                db.execute("INSERT INTO rate_events VALUES (?, ?)", (client_key, now))
                db.commit()
                return Accepted(identifier)
            except BaseException:
                db.rollback()
                raise

    def counts(self) -> dict:
        with self.connection() as db:
            return {
                "enquiries": db.execute("SELECT count(*) FROM enquiries").fetchone()[0],
                "outbox": db.execute("SELECT count(*) FROM outbox").fetchone()[0],
            }

    def claim(self, now: float) -> OutboxJob | None:
        with self.connection() as db:
            db.execute("BEGIN IMMEDIATE")
            try:
                db.execute(
                    "UPDATE outbox SET state='dead', lease_token=NULL, lease_until=NULL, error_code='attempt_limit' WHERE attempts>=5 AND state='processing' AND lease_until<=?",
                    (now,),
                )
                row = db.execute(
                    """SELECT outbox.*, enquiries.payload FROM outbox
                    JOIN enquiries USING(id) WHERE (state='pending' AND available<=?)
                    OR (state='processing' AND lease_until<=?) ORDER BY available, id LIMIT 1""",
                    (now, now),
                ).fetchone()
                if row is None:
                    db.commit()
                    return None
                token = str(uuid.uuid4())
                db.execute(
                    "UPDATE outbox SET state='processing', attempts=attempts+1, lease_until=?, lease_token=? WHERE id=?",
                    (now + 60, token, row["id"]),
                )
                db.commit()
                return OutboxJob(
                    row["id"],
                    Enquiry.from_mapping(json.loads(row["payload"])),
                    token,
                    row["attempts"] + 1,
                )
            except BaseException:
                db.rollback()
                raise

    def complete(self, job: OutboxJob, success: bool, now: float) -> bool:
        with self.connection() as db:
            state = "sent" if success else ("dead" if job.attempt >= 5 else "pending")
            error = None if success else "delivery_failed"
            result = db.execute(
                "UPDATE outbox SET state=?, available=?, error_code=?, lease_until=NULL, lease_token=NULL WHERE id=? AND lease_token=? AND state='processing'",
                (state, now + min(300, 2**job.attempt), error, job.id, job.token),
            )
            return result.rowcount == 1

    def delivery_state(self, identifier: str) -> dict:
        with self.connection() as db:
            row = db.execute(
                "SELECT state, attempts, error_code FROM outbox WHERE id=?", (identifier,)
            ).fetchone()
            return dict(row) if row else {}
