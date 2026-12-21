"""Explicit public TOML / development dotenv / injected environment precedence."""

import os
from collections.abc import Mapping
from pathlib import Path

from common.config.settings.models import Settings


def load_settings(*, environment: Mapping[str, str] | None = None, dotenv_path: Path | None = None):
    from dotenv import dotenv_values
    from dynaconf import Dynaconf

    injected = os.environ if environment is None else environment
    mode = injected.get("SUDEO_ENV", "production")
    if dotenv_path is None and injected.get("SUDEO_DEV_DOTENV_PATH"):
        dotenv_path = Path(injected["SUDEO_DEV_DOTENV_PATH"])
    if mode not in {"production", "development"}:
        raise ValueError("Invalid backend environment")
    if dotenv_path is not None and mode != "development":
        raise ValueError("Development dotenv is forbidden in production")
    config_dir = Path(__file__).resolve().parents[1]
    public = Dynaconf(
        settings_files=[
            str(config_dir / "settings.toml"),
            str(
                config_dir
                / ("settings.dev.toml" if mode == "development" else "settings.prod.toml")
            ),
        ],
        environments=False,
        envvar_prefix=False,
        load_dotenv=False,
        loaders=[],
        core_loaders=["TOML"],
    )
    values = {k: v for k, v in public.as_dict().items() if k.startswith("SUDEO_")}
    if dotenv_path is not None:
        # Parsing does not mutate process environment, and interpolation cannot capture secrets.
        values.update(
            {
                k: v
                for k, v in dotenv_values(dotenv_path, interpolate=False).items()
                if k.startswith("SUDEO_") and v is not None
            }
        )
    values.update({k: v for k, v in injected.items() if k.startswith("SUDEO_")})
    return Settings.from_mapping(values)
