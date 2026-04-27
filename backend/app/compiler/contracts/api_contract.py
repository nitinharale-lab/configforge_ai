from pydantic import BaseModel
from typing import Literal, Any


class Endpoint(BaseModel):
    path: str
    method: Literal["GET", "POST", "PUT", "PATCH", "DELETE"]
    entity: str
    operation: Literal["list", "create", "read", "update", "delete", "custom"]
    request_body: dict[str, Any] | None
    response_body: dict[str, Any]
    required_role: str | None
    validation: dict[str, Any]


class APISchema(BaseModel):
    endpoints: list[Endpoint]
