from pydantic import AliasGenerator, ConfigDict
from pydantic.alias_generators import to_camel, to_pascal

from pydantic_jsonld.expanded import BaseModel, Field, Value


def test_alias() -> None:
    """Test alias."""
    example = "http://www.example.org/"

    class ExampleModel(BaseModel):
        value: Value[int] = Field(..., prefix=example, alias="myValue")

    data = [
        {
            "http://www.example.org/myValue": [{"@value": 1}],
        }
    ]

    model = ExampleModel.model_validate(data)
    dumped = model.model_dump(by_alias=True, exclude_none=True)

    assert dumped == data


def test_validation_and_serialization_alias() -> None:
    """Test validation and serialization alias."""
    example = "http://www.example.org/"

    class ExampleModel1(BaseModel):
        value: Value[int] = Field(..., prefix=example, validation_alias="myValue")

    data_1 = [
        {
            "myValue": [{"@value": 1}],
        }
    ]

    ExampleModel1.model_validate(data_1)

    class ExampleModel2(BaseModel):
        value: Value[int] = Field(..., prefix=example, serialization_alias="myValue")

    model_2 = ExampleModel2(
        value=Value[int](value=1),
    )
    dumped_2 = model_2.model_dump(by_alias=True, exclude_none=True)

    assert dumped_2[0]["myValue"] == [{"@value": 1}]


def test_alias_generator() -> None:
    """Test alias generator."""
    example = "http://www.example.org/"

    class ExampleModel1(BaseModel):
        model_config = ConfigDict(alias_generator=None)

        my_value: Value[int] = Field(..., prefix=example)

    data_1 = [
        {
            "http://www.example.org/my_value": [{"@value": 1}],
        }
    ]

    model_1 = ExampleModel1.model_validate(data_1)
    dumped_1 = model_1.model_dump(by_alias=True, exclude_none=True)

    assert dumped_1 == data_1

    class ExampleModel2(BaseModel):
        model_config = ConfigDict(alias_generator=to_pascal)

        my_value: Value[int] = Field(..., prefix=example)

    data_2 = [
        {
            "http://www.example.org/MyValue": [{"@value": 1}],
        }
    ]

    model_2 = ExampleModel2.model_validate(data_2)
    dumped_2 = model_2.model_dump(by_alias=True, exclude_none=True)

    assert dumped_2 == data_2

    class ExampleModel3(BaseModel):
        model_config = ConfigDict(
            alias_generator=AliasGenerator(
                validation_alias=to_camel,
                serialization_alias=to_pascal,
            )
        )

        my_value: Value[int] = Field(..., prefix=example)

    data_3 = [
        {
            "http://www.example.org/myValue": [{"@value": 1}],
        }
    ]

    model_3 = ExampleModel3.model_validate(data_3)
    dumped_3 = model_3.model_dump(by_alias=True, exclude_none=True)

    assert (
        dumped_3[0]["http://www.example.org/MyValue"]
        == data_3[0]["http://www.example.org/myValue"]
    )
