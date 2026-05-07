from __future__ import annotations

from pydantic_jsonld.common import Context
from pydantic_jsonld.compact import BaseModel
from tests.helpers.data import get_data

context = ["https://www.w3.org/ns/odrl.jsonld"]


class Constraint(BaseModel):
    """Model for ODRL constraints."""

    left_operand: str
    operator: str
    right_operand: str


class Refinement(BaseModel):
    """Model for ODRL refinements."""

    left_operand: str
    operator: str
    right_operand: str


class Permission(BaseModel):
    """Model for ODRL permissions."""

    action: list[str]
    target: list[str] | None = None
    assignee: list[str] | None = None
    assigner: list[str] | None = None
    constraint: list[Constraint] | None = None
    refinement: list[Refinement] | None = None
    duty: list[Duty] | None = None
    uid: str | None = None


class Prohibition(BaseModel):
    """Model for ODRL prohibitions."""

    action: list[str]
    target: list[str] | None = None
    assignee: list[str] | None = None
    assigner: list[str] | None = None
    constraint: list[Constraint] | None = None
    refinement: list[Refinement] | None = None
    duty: list[Duty] | None = None
    uid: str | None = None


class Duty(BaseModel):
    """Model for ODRL duties."""

    action: list[str]
    target: list[str] | None = None
    assignee: list[str] | None = None
    assigner: list[str] | None = None
    constraint: list[Constraint] | None = None
    refinement: list[Refinement] | None = None
    duty: list[Duty] | None = None
    consequence: list[Consequence] | None = None
    uid: str | None = None


class Consequence(BaseModel):
    """Model for ODRL consequences."""

    action: list[str]
    target: list[str] | None = None
    assignee: list[str] | None = None
    assigner: list[str] | None = None
    constraint: list[Constraint] | None = None
    refinement: list[Refinement] | None = None
    duty: list[Duty] | None = None
    uid: str | None = None


class Policy(BaseModel):
    """Model for ODRL policies."""

    context: Context = context
    type: str = "Policy"
    permission: list[Permission] | None = None
    prohibition: list[Prohibition] | None = None
    duty: list[Duty] | None = None
    uid: str | None = None


def test_validation() -> None:
    """Test validation of an ODRL policy."""
    data = get_data("odrl_policy.json")
    Policy.model_validate(data)


def test_dumping() -> None:
    """Test dumping of an ODRL policy."""
    data = get_data("odrl_policy.json")
    policy = Policy.model_validate(data)
    data_dumped = policy.model_dump(by_alias=True, exclude_none=True)

    assert data_dumped == data
