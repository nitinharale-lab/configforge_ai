from pydantic import BaseModel
from typing import Literal


class UIComponent(BaseModel):
    type: Literal["form", "table", "chart", "card", "button", "nav", "text"]
    entity: str | None
    api_endpoint: str | None
    fields: list[str]
    actions: list[str]


class UIPage(BaseModel):
    name: str
    route: str
    required_role: str | None
    layout: Literal["dashboard", "form", "table", "detail", "auth", "landing"]
    components: list[UIComponent]


class UISchema(BaseModel):
    pages: list[UIPage]
