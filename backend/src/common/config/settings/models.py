"""Typed configuration data. Adapter creation belongs to the composition layer."""

import ipaddress
from email.headerregistry import Address
from pathlib import Path
from typing import Literal
from urllib.parse import urlsplit

from pydantic import BaseModel, ConfigDict, Field, SecretStr


class ConfigurationData(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid", hide_input_in_errors=True)

    def __repr__(self):
        return f"{type(self).__name__}(<redacted>)"

    def __str__(self):
        return self.__repr__()


class SmtpSettings(ConfigurationData):
    host: str
    port: int = Field(ge=1, le=65535)
    sender: str
    mode: Literal["starttls", "ssl", "plain"]
    username: SecretStr
    password: SecretStr
    allow_insecure_loopback: bool = False


class EnquiriesSettings(ConfigurationData):
    database_path: Path
    smtp: SmtpSettings


class Settings(ConfigurationData):
    development: bool
    stand_docs: bool = False
    origins: tuple[str, ...]
    enquiries: EnquiriesSettings

    @classmethod
    def from_mapping(cls, env):
        try:
            mode = env.get("SUDEO_ENV", "production")
            if mode not in {"production", "development"}:
                raise ValueError
            development = mode == "development"
            stand_docs = env.get("SUDEO_STAND_DOCS", "false")
            if stand_docs not in {"true", "false"}:
                raise ValueError
            origins = tuple(
                value.strip()
                for value in env.get("SUDEO_ALLOWED_ORIGINS", "").split(",")
                if value.strip()
            )
            if not origins:
                raise ValueError
            for origin in origins:
                parsed = urlsplit(origin)
                local = (
                    development
                    and parsed.scheme == "http"
                    and parsed.hostname in {"localhost", "127.0.0.1", "::1"}
                )
                if (
                    not (parsed.scheme == "https" or local)
                    or not parsed.hostname
                    or parsed.username is not None
                    or parsed.password is not None
                    or parsed.path
                    or parsed.query
                    or parsed.fragment
                    or any(c in origin for c in "?#\r\n\\")
                ):
                    raise ValueError
                parsed.port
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
            smtp_mode = env.get("SUDEO_SMTP_MODE", "starttls")
            host = env.get("SUDEO_SMTP_HOST", "")
            if not host or any(c in host for c in " /@\r\n"):
                raise ValueError
            if smtp_mode == "plain" and not (
                development and flag == "true" and ipaddress.ip_address(host).is_loopback
            ):
                raise ValueError
            sender = env.get("SUDEO_MAIL_FROM", "")
            address = Address(addr_spec=sender)
            if (
                not sender.isascii()
                or not address.username
                or not address.domain
                or any(c in sender for c in "\r\n")
            ):
                raise ValueError
            username = env.get("SUDEO_SMTP_USER", "")
            password = env.get("SUDEO_SMTP_PASSWORD", "")
            if bool(username) != bool(password):
                raise ValueError
            smtp = SmtpSettings(
                host=host,
                port=int(env.get("SUDEO_SMTP_PORT", "587")),
                sender=sender,
                mode=smtp_mode,
                username=SecretStr(username),
                password=SecretStr(password),
                allow_insecure_loopback=development and flag == "true",
            )
            return cls(
                development=development,
                stand_docs=stand_docs == "true",
                origins=origins,
                enquiries=EnquiriesSettings(database_path=path, smtp=smtp),
            )
        except (ValueError, TypeError):
            raise ValueError(
                "Invalid backend configuration; check origins, persistence and SMTP settings"
            ) from None

    @classmethod
    def from_env(cls):
        from common.config.settings.loader import load_settings

        return load_settings()
