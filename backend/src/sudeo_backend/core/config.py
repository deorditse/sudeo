"""Application settings and explicit feature configuration composition."""

import os
from dataclasses import dataclass
from urllib.parse import urlsplit

from sudeo_backend.modules.enquiries.config import EnquiriesSettings


@dataclass(frozen=True, repr=False)
class Settings:
    development: bool
    origins: tuple[str, ...]
    enquiries: EnquiriesSettings

    def __repr__(self):
        return "Settings(<redacted>)"

    @classmethod
    def from_mapping(cls, env):
        try:
            mode = env.get("SUDEO_ENV", "production")
            if mode not in {"production", "development"}:
                raise ValueError
            development = mode == "development"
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
            return cls(
                development, origins, EnquiriesSettings.from_mapping(env, development=development)
            )
        except (ValueError, TypeError):
            raise ValueError(
                "Invalid backend configuration; check environment, origins and feature settings"
            ) from None

    @classmethod
    def from_env(cls):
        class EnvironmentSource:
            def get(self, key, default=None):
                if not key.startswith("SUDEO_"):
                    raise ValueError("Unsupported environment namespace")
                return os.getenv(key, default)

            def __repr__(self):
                return "<backend environment redacted>"

        return cls.from_mapping(EnvironmentSource())
