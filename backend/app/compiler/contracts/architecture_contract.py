from pydantic import BaseModel


class Module(BaseModel):
    name: str
    responsibility: str
    entities_used: list[str]


class UserFlow(BaseModel):
    name: str
    actor: str
    steps: list[str]


class DataFlow(BaseModel):
    source: str
    target: str
    description: str


class RoleDesc(BaseModel):
    name: str
    description: str


class RoleModel(BaseModel):
    roles: list[RoleDesc]


class ArchitectureIR(BaseModel):
    app_name: str
    modules: list[Module]
    user_flows: list[UserFlow]
    data_flows: list[DataFlow]
    role_model: RoleModel
