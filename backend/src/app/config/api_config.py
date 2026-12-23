"""Explicit adapter composition; settings remain typed data only."""

from common.config.settings.models import SmtpSettings
from infrastructure.mail.smtp import SmtpMailer


def build_mailer(settings: SmtpSettings) -> SmtpMailer:
    return SmtpMailer(
        host=settings.host,
        port=settings.port,
        sender=settings.sender,
        mode=settings.mode,
        username=settings.username.get_secret_value(),
        password=settings.password.get_secret_value(),
        allow_insecure_loopback=settings.allow_insecure_loopback,
    )
