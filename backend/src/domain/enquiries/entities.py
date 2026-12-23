import re
from dataclasses import dataclass
from datetime import datetime

SERVICES = frozenset(
    {
        "",
        "ai-agents",
        "web-development",
        "mobile-apps",
        "digital-marketing",
        "crm",
        "contextual-advertising",
        "seo",
        "targeted-advertising",
        "smm",
    }
)


class InvalidEnquiry(ValueError):
    def __init__(self, fields: tuple[str, ...] = ("body",)):
        super().__init__("Invalid enquiry")
        self.fields = fields


@dataclass(frozen=True, slots=True)
class Enquiry:
    name: str
    contact: str
    service: str
    task: str
    page: str
    submitted_at: str
    utm: tuple[tuple[str, str | None], ...]

    @classmethod
    def from_mapping(cls, data: dict) -> "Enquiry":
        if not isinstance(data, dict):
            raise InvalidEnquiry()
        allowed = {"name", "contact", "service", "task", "page", "submittedAt", "utm"}
        if set(data) - allowed:
            raise InvalidEnquiry()
        fields = []
        values = {}
        for key, low, high in [
            ("name", 2, 100),
            ("contact", 1, 200),
            ("task", 20, 4000),
            ("page", 1, 512),
            ("submittedAt", 1, 64),
        ]:
            value = data.get(key)
            if not isinstance(value, str) or not low <= len(value.strip()) <= high:
                fields.append(key)
                values[key] = ""
            else:
                values[key] = value.strip()
        if any(c in values["name"] + values["contact"] for c in "\r\n\x00"):
            fields.append("contact")
        contact = values["contact"]
        email = re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", contact)
        telegram = re.fullmatch(r"@[A-Za-z0-9_]{5,32}", contact)
        phone = (
            re.fullmatch(r"\+?[0-9 ()-]+", contact) and 7 <= len(re.sub(r"\D", "", contact)) <= 15
        )
        if not (email or telegram or phone):
            fields.append("contact")
        service = data.get("service", "")
        if not isinstance(service, str) or service not in SERVICES:
            fields.append("service")
        if not re.fullmatch(r"/(?:[A-Za-z0-9_-]+/)*[A-Za-z0-9_-]*", values["page"]):
            fields.append("page")
        try:
            if datetime.fromisoformat(values["submittedAt"]).tzinfo is None:
                fields.append("submittedAt")
        except ValueError:
            fields.append("submittedAt")
        utm = data.get("utm", {})
        if not isinstance(utm, dict) or set(utm) - {"source", "medium", "campaign"}:
            fields.append("utm")
            utm = {}
        if any(v is not None and (not isinstance(v, str) or len(v) > 200) for v in utm.values()):
            fields.append("utm")
        if fields:
            raise InvalidEnquiry(tuple(sorted(set(fields))))
        return cls(
            name=values["name"],
            contact=contact,
            service=service,
            task=values["task"],
            page=values["page"],
            submitted_at=values["submittedAt"],
            utm=tuple((key, utm.get(key)) for key in ["source", "medium", "campaign"]),
        )

    def to_mapping(self) -> dict:
        return {
            "name": self.name,
            "contact": self.contact,
            "service": self.service,
            "task": self.task,
            "page": self.page,
            "submittedAt": self.submitted_at,
            "utm": dict(self.utm),
        }
