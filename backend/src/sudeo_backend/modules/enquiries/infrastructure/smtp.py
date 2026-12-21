import ipaddress
import smtplib
import ssl
from datetime import datetime, timezone
from email.headerregistry import Address
from email.message import EmailMessage
from email.policy import SMTP
from email.utils import format_datetime

from sudeo_backend.modules.enquiries.domain.enquiry import Enquiry


class MailDeliveryError(RuntimeError):
    pass


class SmtpMailer:
    def __init__(
        self,
        *,
        host: str,
        port: int,
        sender: str,
        mode: str = "starttls",
        username: str = "",
        password: str = "",
        allow_insecure_loopback: bool = False,
    ):
        if not host or any(c in host for c in " /@\r\n") or not 1 <= port <= 65535:
            raise ValueError("Invalid SMTP host or port")
        if mode not in {"starttls", "ssl", "plain"}:
            raise ValueError("Invalid SMTP TLS mode")
        if mode == "plain":
            try:
                loopback = ipaddress.ip_address(host).is_loopback
            except ValueError:
                loopback = False
            if not (loopback and allow_insecure_loopback):
                raise ValueError("Plain SMTP requires an explicitly enabled loopback test sink")
        try:
            address = Address(addr_spec=sender)
            if (
                not sender.isascii()
                or not address.username
                or not address.domain
                or any(c in sender for c in "\r\n")
            ):
                raise ValueError
        except (ValueError, TypeError):
            raise ValueError("Invalid SMTP sender") from None
        if bool(username) != bool(password):
            raise ValueError("SMTP authentication requires both fields")
        self.host, self.port, self.sender, self.mode = host, port, sender, mode
        self.username, self.password = username, password

    def send(self, enquiry: Enquiry, identifier: str) -> None:
        message = EmailMessage(policy=SMTP)
        message["From"] = self.sender
        message["To"] = "info@sudeo.ru"
        message["Subject"] = "SUDEO: новое обращение"
        message["Date"] = format_datetime(datetime.now(timezone.utc))
        message["Message-ID"] = f"<enquiry-{identifier}@{Address(addr_spec=self.sender).domain}>"
        if (
            "@" in enquiry.contact
            and not enquiry.contact.startswith("@")
            and enquiry.contact.isascii()
        ):
            try:
                reply = Address(addr_spec=enquiry.contact)
                if reply.username and reply.domain:
                    message["Reply-To"] = reply
            except ValueError:
                pass
        message.set_content(
            f"Заявка: {identifier}\nИмя: {enquiry.name}\nКонтакт: {enquiry.contact}\n"
            f"Услуга: {enquiry.service or 'не выбрана'}\nСтраница: {enquiry.page}\n"
            f"Время формы: {enquiry.submitted_at}\nUTM: {dict(enquiry.utm)}\n\n{enquiry.task}\n"
        )
        try:
            if self.mode == "ssl":
                connection = smtplib.SMTP_SSL(
                    self.host, self.port, timeout=10, context=ssl.create_default_context()
                )
            else:
                connection = smtplib.SMTP(self.host, self.port, timeout=10)
            with connection as smtp:
                if self.mode == "starttls":
                    smtp.starttls(context=ssl.create_default_context())
                if self.username:
                    smtp.login(self.username, self.password)
                refused = smtp.send_message(
                    message, from_addr=self.sender, to_addrs=["info@sudeo.ru"]
                )
                if refused:
                    raise MailDeliveryError("SMTP delivery failed")
        except Exception:
            raise MailDeliveryError("SMTP delivery failed") from None
