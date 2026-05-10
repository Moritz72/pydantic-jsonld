from pydantic import AliasGenerator, ConfigDict
from pydantic.alias_generators import to_camel, to_pascal

from pydantic_jsonld.compact import BaseModel, Field, Value


def test_alias() -> None:
    """Test alias."""

    class ExampleModel1(BaseModel):
        value: Value[int] = Field(..., alias="myValue")

    data_1 = {"@context": {"@vocab": "http://www.example.org/"}, "myValue": 1}

    model_1 = ExampleModel1.model_validate(data_1)
    dumped_1 = model_1.model_dump(by_alias=True, exclude_none=True)

    assert dumped_1 == data_1

    class ExampleModel2(BaseModel):
        value: Value[int] = Field(..., term="ex", alias="myValue")

    data_2 = {"@context": {"ex": "http://www.example.org/"}, "ex:myValue": 1}

    model_2 = ExampleModel2.model_validate(data_2)
    dumped_2 = model_2.model_dump(by_alias=True, exclude_none=True)

    assert dumped_2 == data_2


def test_validation_and_serialization_alias() -> None:
    """Test validation and serialization alias."""

    class ExampleModel1(BaseModel):
        value: Value[int] = Field(..., validation_alias="myValue")

    data_1 = {"@context": {"@vocab": "http://www.example.org/"}, "myValue": 1}

    ExampleModel1.model_validate(data_1)

    class ExampleModel2(BaseModel):
        value: Value[int] = Field(..., term="ex", validation_alias="myValue")

    data_2 = {"@context": {"ex": "http://www.example.org/"}, "myValue": 1}

    ExampleModel2.model_validate(data_2)

    class ExampleModel3(BaseModel):
        value: Value[int] = Field(..., serialization_alias="myValue")

    model_3 = ExampleModel3(
        context={"@vocab": "http://www.example.org/"},
        value=1,
    )
    dumped_3 = model_3.model_dump(by_alias=True, exclude_none=True)

    assert dumped_3["myValue"] == 1

    class ExampleModel4(BaseModel):
        value: Value[int] = Field(..., term="ex", serialization_alias="myValue")

    model_4 = ExampleModel4(
        context={"ex": "http://www.example.org/"},
        value=1,
    )
    dumped_4 = model_4.model_dump(by_alias=True, exclude_none=True)

    assert dumped_4["myValue"] == 1


def test_alias_generator() -> None:
    """Test alias generator."""

    class ExampleModel1(BaseModel):
        model_config = ConfigDict(alias_generator=None)

        my_value: Value[int]

    data_1 = {"@context": {"@vocab": "http://www.example.org/"}, "my_value": 1}

    model_1 = ExampleModel1.model_validate(data_1)
    dumped_1 = model_1.model_dump(by_alias=True, exclude_none=True)

    assert dumped_1 == data_1

    class ExampleModel2(BaseModel):
        model_config = ConfigDict(alias_generator=to_pascal)

        my_value: Value[int]

    data_2 = {"@context": {"@vocab": "http://www.example.org/"}, "MyValue": 1}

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

        my_value: Value[int]

    data_3 = {"@context": {"@vocab": "http://www.example.org/"}, "myValue": 1}

    model_3 = ExampleModel3.model_validate(data_3)
    dumped_3 = model_3.model_dump(by_alias=True, exclude_none=True)

    assert dumped_3["MyValue"] == data_3["myValue"]
