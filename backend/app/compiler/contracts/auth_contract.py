from pydantic import BaseModel


class AuthRole(BaseModel):
    name: str
    permissions: list[str]


class AccessRule(BaseModel):
    role: str
    resource: str
    actions: list[str]


class AuthSchema(BaseModel):
    auth_required: bool
    roles: list[AuthRole]
    access_rules: list[AccessRule]
