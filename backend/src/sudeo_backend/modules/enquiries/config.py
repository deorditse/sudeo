"""Only enquiries owns its persistence and mail configuration."""

from dataclasses import dataclass
from pathlib import Path

from sudeo_backend.modules.enquiries.infrastructure.smtp import SmtpMailer


@dataclass(frozen=True, repr=False)
class EnquiriesSettings:
    database_path: Path
    smtp: SmtpMailer

    def __repr__(self):
        return "EnquiriesSettings(<redacted>)"

    @classmethod
    def from_mapping(cls, env, *, development: bool):
        try:
            raw_path = env.get("SUDEO_DATABASE_PATH", "")
            path = Path(raw_path)
            if not raw_path or not path.is_absolute() or path.is_symlink():
                raise ValueError
            checkout = next(
                (
                    p.parent
                    for p in Path(__file__).resolve().parents
                    if p.name == "backend"
                    and (p / "pyproject.toml").is_file()
                    and (p.parent / ".git").exists()
                ),
                None,
            )
            if checkout is not None and path.parent.resolve().is_relative_to(checkout):
                raise ValueError
            flag = env.get("SUDEO_ALLOW_INSECURE_LOOPBACK", "false")
            if flag not in {"true", "false"}:
                raise ValueError
            mode = env.get("SUDEO_SMTP_MODE", "starttls")
            if mode == "plain" and not development:
                raise ValueError
            smtp = SmtpMailer(
                host=env.get("SUDEO_SMTP_HOST", ""),
                port=int(env.get("SUDEO_SMTP_PORT", "587")),
                sender=env.get("SUDEO_MAIL_FROM", ""),
                mode=mode,
                username=env.get("SUDEO_SMTP_USER", ""),
                password=env.get("SUDEO_SMTP_PASSWORD", ""),
                allow_insecure_loopback=development and flag == "true",
            )
            return cls(path, smtp)
        except (ValueError, TypeError):
            raise ValueError(
                "Invalid enquiries configuration; check outside-checkout database path and SMTP settings"
            ) from None
