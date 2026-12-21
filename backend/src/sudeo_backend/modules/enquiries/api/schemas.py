from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from sudeo_backend.modules.enquiries.domain.enquiry import SERVICES


class CampaignTags(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    source: str | None = Field(default=None, max_length=200)
    medium: str | None = Field(default=None, max_length=200)
    campaign: str | None = Field(default=None, max_length=200)


class EnquiryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)
    name: str = Field(min_length=2, max_length=100)
    contact: str = Field(min_length=1, max_length=200)
    service: str = Field(default="", json_schema_extra={"enum": sorted(SERVICES)})
    task: str = Field(min_length=20, max_length=4000)
    page: str = Field(min_length=1, max_length=512)
    submitted_at: str = Field(alias="submittedAt", min_length=1, max_length=64)
    utm: CampaignTags = Field(default_factory=CampaignTags)


class EnquiryAccepted(BaseModel):
    status: Literal["accepted"] = "accepted"
    durable: Literal[True] = True
    id: str = Field(min_length=1)
