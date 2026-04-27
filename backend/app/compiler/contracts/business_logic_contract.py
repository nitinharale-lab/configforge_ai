from pydantic import BaseModel


class BusinessRule(BaseModel):
    name: str
    description: str
    trigger: str
    condition: str
    action: str
    entities_used: list[str]
    roles_affected: list[str]


class BusinessLogicSchema(BaseModel):
    rules: list[BusinessRule]
