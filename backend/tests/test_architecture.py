import ast
import importlib.util
import re
import sys
from pathlib import Path

import pytest

from sudeo_backend.modules.enquiries.domain.enquiry import SERVICES


def violations(root):
    found = []
    for layer in ("domain", "application"):
        allowed = {
            f"sudeo_backend.modules.enquiries.{layer}",
            "sudeo_backend.modules.enquiries.domain",
        }
        for path in (root / layer).rglob("*.py"):
            package = "sudeo_backend.modules.enquiries." + ".".join(
                path.relative_to(root).parent.parts
            )
            for node in ast.walk(ast.parse(path.read_text())):
                imports = []
                if isinstance(node, ast.Import):
                    imports = [alias.name for alias in node.names]
                elif isinstance(node, ast.ImportFrom):
                    name = "." * node.level + (node.module or "")
                    imports = [importlib.util.resolve_name(name, package) if node.level else name]
                for name in imports:
                    if name.split(".")[0] in {
                        "sqlite3",
                        "smtplib",
                        "ssl",
                        "socket",
                        "http",
                        "urllib",
                        "subprocess",
                        "os",
                        "pathlib",
                    }:
                        found.append((str(path.relative_to(root)), name))
                        continue
                    if name.split(".")[0] in sys.stdlib_module_names:
                        continue
                    if not any(
                        name == prefix or name.startswith(prefix + ".") for prefix in allowed
                    ):
                        found.append((str(path.relative_to(root)), name))
    return found


@pytest.mark.parametrize(
    "statement",
    [
        "from fastapi import FastAPI",
        "import sqlite3",
        "import smtplib",
        "from sudeo_backend.modules.enquiries.infrastructure.sqlite import SqliteStore",
        "from ..infrastructure.smtp import SmtpMailer",
    ],
)
def test_dependency_guard_detects_forbidden_outer_layer_imports(tmp_path, statement):
    path = tmp_path / "domain" / "enquiry.py"
    path.parent.mkdir()
    path.write_text(statement)
    assert violations(tmp_path), "architecture checker must not pass a broken fixture"


def test_domain_and_application_are_framework_and_adapter_independent():
    source = Path(__file__).resolve().parents[1] / "src" / "sudeo_backend/modules/enquiries"
    assert violations(source) == []


def test_service_values_match_existing_frontend_catalog():
    frontend = Path(__file__).resolve().parents[2] / "frontend/src/shared/content/siteContent.ts"
    slugs = set(re.findall(r'\bslug"?\s*:\s*"([^"]+)"', frontend.read_text()))
    assert slugs
    assert SERVICES == slugs | {""}
