from collections.abc import Mapping
from dataclasses import dataclass, field
from urllib.parse import urlsplit

from aiogram.utils.token import TokenValidationError, validate_token

SYNTHETIC_TOKEN = "123456789:SYNTHETIC_NOT_A_REAL_TELEGRAM_TOKEN"


class ConfigurationError(ValueError):
    def __init__(self):
        super().__init__("Invalid bot configuration")


@dataclass(frozen=True)
class Settings:
    token: str = field(repr=False)
    api_origin: str = "https://api.telegram.org"

    @classmethod
    def load(cls, env: Mapping[str, str]) -> "Settings":
        token = env.get("TELEGRAM_BOT_TOKEN", "")
        try:
            validate_token(token)
        except TokenValidationError:
            raise ConfigurationError() from None
        origin = env.get("SUDEO_BOT_API_ORIGIN", "https://api.telegram.org")
        if origin != "https://api.telegram.org":
            try:
                url = urlsplit(origin)
                valid = (
                    env.get("SUDEO_BOT_TEST_MODE") == "true"
                    and token == SYNTHETIC_TOKEN
                    and url.scheme == "http"
                    and url.hostname in {"127.0.0.1", "localhost", "::1", "telegram-fixture"}
                    and url.port is not None
                    and not url.username
                    and not url.password
                    and not url.query
                    and not url.fragment
                    and url.path == ""
                )
            except ValueError:
                valid = False
            if not valid:
                raise ConfigurationError()
        return cls(token=token, api_origin=origin)
