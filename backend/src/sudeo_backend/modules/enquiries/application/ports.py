from dataclasses import dataclass
from typing import Protocol

from sudeo_backend.modules.enquiries.domain.enquiry import Enquiry


class IdempotencyConflict(ValueError):
    def __init__(self):
        super().__init__("Idempotency conflict")


class RateLimited(ValueError):
    def __init__(self):
        super().__init__("Rate limit exceeded")


class OutboxFull(ValueError):
    def __init__(self):
        super().__init__("Outbox capacity exceeded")


class StorageUnavailable(RuntimeError):
    pass


@dataclass(frozen=True, slots=True)
class Accepted:
    id: str


class EnquiryStore(Protocol):
    def accept(self, enquiry: Enquiry, key: str, client: str, now: float) -> Accepted: ...


@dataclass(frozen=True, slots=True)
class OutboxJob:
    id: str
    enquiry: Enquiry
    token: str
    attempt: int


class OutboxStore(Protocol):
    def claim(self, now: float) -> OutboxJob | None: ...
    def complete(self, job: OutboxJob, success: bool, now: float) -> bool: ...


class Mailer(Protocol):
    def send(self, enquiry: Enquiry, identifier: str) -> None: ...
