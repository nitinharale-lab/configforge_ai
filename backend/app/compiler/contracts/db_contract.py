from pydantic import BaseModel
from typing import Literal


class DBReference(BaseModel):
    table: str
    field: str


class DBField(BaseModel):
    name: str
    type: Literal["TEXT", "INTEGER", "REAL", "BOOLEAN", "DATE", "DATETIME"]
    primary_key: bool
    nullable: bool
    unique: bool
    references: DBReference | None = None


class DBTable(BaseModel):
    name: str
    fields: list[DBField]


class DBSchema(BaseModel):
    tables: list[DBTable]
