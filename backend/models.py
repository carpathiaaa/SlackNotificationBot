from datetime import datetime
from typing import Literal, Optional

from pydantic import BaseModel, ConfigDict, Field


class CustomerRecord(BaseModel):
    id: str
    created_at: datetime
    name: str
    work_email: str
    company: str
    role: str
    company_size: str
    biggest_challenge: Optional[str] = None


class CustomerWebhookPayload(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    type: Literal["INSERT"]
    table: Literal["customers"]
    db_schema: Literal["public"] = Field(alias="schema")
    record: CustomerRecord
    old_record: Optional[dict] = None


class ExpertRecord(BaseModel):
    id: str
    created_at: datetime
    full_name: str
    work_email: str
    current_role_company: str
    area_of_expertise: str
    years_of_experience: str
    linkedin_url: Optional[str] = None


class ExpertWebhookPayload(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    type: Literal["INSERT"]
    table: Literal["experts"]
    db_schema: Literal["public"] = Field(alias="schema")
    record: ExpertRecord
    old_record: Optional[dict] = None


class ParticipantRecord(BaseModel):
    id: str
    created_at: datetime
    full_name: str
    email: str
    occupation: str
    ai_usage: str
    topics: Optional[str] = None


class ParticipantWebhookPayload(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    type: Literal["INSERT"]
    table: Literal["participants"]
    db_schema: Literal["public"] = Field(alias="schema")
    record: ParticipantRecord
    old_record: Optional[dict] = None
