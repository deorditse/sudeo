"""One version source: installed project metadata generated from pyproject.toml."""

from importlib.metadata import version


def service_version() -> str:
    return version("sudeo-backend")
