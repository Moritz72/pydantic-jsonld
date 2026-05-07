from pydantic_jsonld.common import Context
from pydantic_jsonld.compact import BaseModel, Field

abc = "abc"
context = {abc: "http://www.example.com/"}


class ExampleModel(BaseModel):
    """Example JSON-LD model."""

    context: Context = context
    some_key: str = Field(namespace=abc)


def test_validation() -> None:
    """Test validation of an ODRL policy."""
    data = {"@context": context, "abc:someKey": "value"}
    ExampleModel.model_validate(data)
