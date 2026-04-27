from pydantic import BaseModel
from typing import Literal


class IntentField(BaseModel):
    name: str
    type: Literal["string", "number", "boolean", "date", "datetime", "email", "enum", "currency"]
    required: bool
    description: str


class IntentEntity(BaseModel):
    name: str
    description: str
    fields: list[IntentField]


class IntentIR(BaseModel):
    app_name: str
    app_type: str
    description: str
    primary_users: list[str]
    features: list[str]
    entities: list[IntentEntity]
    roles: list[str]
    permissions: list[str]
    business_rules: list[str]
    integrations: list[str]
    ambiguities: list[str]
    assumptions: list[str]
