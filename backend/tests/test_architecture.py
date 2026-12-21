import ast
import importlib.util
import re
import sys
from pathlib import Path

import pytest

from domain.enquiries.entities import SERVICES

IO_MODULES = {
    "sqlite3",
    "smtplib",
    "ssl",
    "socket",
    "http",
    "urllib",
    "subprocess",
    "os",
    "pathlib",
    "io",
}


def violations(source):
    found = []
    rules = [
        (source / "domain", ("domain",), True),
        (source / "app/use_cases", ("app.use_cases", "domain"), True),
        (source / "common", ("common",), False),
        (source / "infrastructure", ("infrastructure", "domain"), False),
    ]
    for folder, allowed, pure in rules:
        for path in folder.rglob("*.py"):
            package = ".".join(path.relative_to(source).parent.parts)
            for node in ast.walk(ast.parse(path.read_text())):
                imports = []
                if isinstance(node, ast.Import):
                    imports = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    name = "." * node.level + (node.module or "")
                    try:
                        imports = [
                            importlib.util.resolve_name(name, package) if node.level else name
                        ]
                    except ImportError:
                        found.append((str(path.relative_to(source)), name))
                        continue
                for name in imports:
                    top = name.split(".")[0]
                    if pure and top in IO_MODULES:
                        found.append((str(path.relative_to(source)), name))
                    elif top in {
                        "app",
                        "domain",
                        "infrastructure",
                        "common",
                        "sudeo_backend",
                        "external",
                        "tg_bot",
                    }:
                        if not any(
                            name == prefix or name.startswith(prefix + ".") for prefix in allowed
                        ):
                            found.append((str(path.relative_to(source)), name))
                    elif pure and top not in sys.stdlib_module_names:
                        found.append((str(path.relative_to(source)), name))
    return found


@pytest.mark.parametrize(
    "layer,statement",
    [
        ("domain", "from fastapi import FastAPI"),
        ("domain", "import sqlite3"),
        ("domain", "import smtplib"),
        ("domain", "from infrastructure.mail.smtp import SmtpMailer"),
        ("domain", "from ...infrastructure.mail.smtp import SmtpMailer"),
        ("app/use_cases", "from infrastructure.persistence.enquiries import SqliteStore"),
        ("app/use_cases", "from common.config.settings.models import Settings"),
        ("common", "from app.api.api import create_app"),
        ("infrastructure", "from app.api.schemas.enquiries import EnquiryRequest"),
    ],
)
def test_dependency_guard_detects_forbidden_outer_layer_imports(tmp_path, layer, statement):
    path = tmp_path / layer / "broken.py"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(statement)
    assert violations(tmp_path), "architecture checker must reject a broken fixture"


def test_reference_dependency_direction_across_all_owned_layers():
    source = Path(__file__).resolve().parents[1] / "src"
    assert violations(source) == []


def test_service_values_match_existing_frontend_catalog():
    frontend = Path(__file__).resolve().parents[2] / "frontend/src/shared/content/siteContent.ts"
    slugs = set(re.findall(r'\bslug"?\s*:\s*"([^"]+)"', frontend.read_text()))
    assert slugs
    assert SERVICES == slugs | {""}
