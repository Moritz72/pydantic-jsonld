from pydantic_jsonld.expanded import BaseModel, Field, Value


def test_simple_usage() -> None:
    """Test simple usage."""
    example = "http://www.example.org/"

    class PersonModel(BaseModel):
        name: Value[str] = Field(..., prefix=example)
        age: Value[int] = Field(..., prefix=example)

    person_data = [
        {
            "http://www.example.org/age": [{"@value": 30}],
            "http://www.example.org/name": [{"@value": "Alice"}],
        }
    ]
    person_model = PersonModel.model_validate(person_data)

    assert person_model.name.value == "Alice"
    assert person_model.age.value == 30

    person_dumped = person_model.model_dump(by_alias=True, exclude_none=True)
    assert person_dumped == person_data

    class AreaModel(BaseModel):
        height: Value[float] = Field(..., prefix=example)
        length: Value[float] = Field(..., prefix=example)

    area_data = [
        {
            "http://www.example.org/height": [{"@value": 20}],
            "http://www.example.org/length": [{"@value": 10}],
        }
    ]
    area_model = AreaModel.model_validate(area_data)

    assert area_model.height.value == 20.0
    assert area_model.length.value == 10.0

    area_dumped = area_model.model_dump(by_alias=True, exclude_none=True)
    assert area_dumped == area_data

    class ProductModel(BaseModel):
        name: Value[str] = Field(..., prefix=example)
        price: Value[float] = Field(..., prefix=example)
        in_stock: Value[bool] = Field(..., prefix=example)

    product_data = [
        {
            "http://www.example.org/inStock": [{"@value": False}],
            "http://www.example.org/name": [{"@value": "Notebook"}],
            "http://www.example.org/price": [{"@value": 12.99}],
        }
    ]
    product_model = ProductModel.model_validate(product_data)

    assert product_model.name.value == "Notebook"
    assert product_model.price.value == 12.99
    assert product_model.in_stock.value is False

    product_dumped = product_model.model_dump(by_alias=True, exclude_none=True)
    assert product_dumped == product_data


def test_complex_values() -> None:
    """Test complex values."""
    example = "http://www.example.org/"

    class PersonModel(BaseModel):
        name: Value[str] = Field(..., prefix=example)
        age: Value[int] = Field(..., prefix=example)

    person_data = [
        {
            "http://www.example.org/age": [
                {
                    "@type": "http://www.w3.org/2001/XMLSchema#integer",
                    "@value": 30,
                }
            ],
            "http://www.example.org/name": [
                {
                    "@language": "en",
                    "@value": "Alice",
                }
            ],
        }
    ]
    person_model = PersonModel.model_validate(person_data)

    assert person_model.name.value == "Alice"
    assert person_model.name.language == "en"
    assert person_model.age.value == 30
    assert person_model.age.type == "http://www.w3.org/2001/XMLSchema#integer"

    person_dumped = person_model.model_dump(by_alias=True, exclude_none=True)
    assert person_dumped == person_data

    class AreaModel(BaseModel):
        height: Value[float] = Field(..., prefix=example)
        length: Value[float] = Field(..., prefix=example)

    area_data = [
        {
            "http://www.example.org/height": [
                {"@type": "http://www.w3.org/2001/XMLSchema#double", "@value": 20}
            ],
            "http://www.example.org/length": [
                {"@type": "http://www.w3.org/2001/XMLSchema#double", "@value": 10}
            ],
        }
    ]
    area_model = AreaModel.model_validate(area_data)

    assert area_model.height.value == 20.0
    assert area_model.height.type == "http://www.w3.org/2001/XMLSchema#double"
    assert area_model.length.value == 10.0
    assert area_model.length.type == "http://www.w3.org/2001/XMLSchema#double"

    area_dumped = area_model.model_dump(by_alias=True, exclude_none=True)
    assert area_dumped == area_data

    class ProductModel(BaseModel):
        name: Value[str] = Field(..., prefix=example)
        price: Value[float] = Field(..., prefix=example)
        in_stock: Value[bool] = Field(..., prefix=example)

    product_data = [
        {
            "http://www.example.org/inStock": [
                {
                    "@type": "http://www.w3.org/2001/XMLSchema#boolean",
                    "@value": False,
                }
            ],
            "http://www.example.org/name": [
                {
                    "@language": "en",
                    "@value": "Notebook",
                }
            ],
            "http://www.example.org/price": [
                {
                    "@type": "http://www.w3.org/2001/XMLSchema#decimal",
                    "@value": 12.99,
                }
            ],
        }
    ]
    product_model = ProductModel.model_validate(product_data)

    assert product_model.name.value == "Notebook"
    assert product_model.name.language == "en"
    assert product_model.price.value == 12.99
    assert product_model.price.type == "http://www.w3.org/2001/XMLSchema#decimal"
    assert product_model.in_stock.value is False
    assert product_model.in_stock.type == "http://www.w3.org/2001/XMLSchema#boolean"

    product_dumped = product_model.model_dump(by_alias=True, exclude_none=True)
    assert product_dumped == product_data


def test_optional_properties() -> None:
    """Test optional properties."""
    example = "http://www.example.org/"

    class PersonModel(BaseModel):
        name: Value[str] = Field(..., prefix=example)
        age: Value[int] | None = Field(None, prefix=example)

    person_data = [
        {
            "http://www.example.org/name": [{"@value": "Alice"}],
        }
    ]
    person_model = PersonModel.model_validate(person_data)

    assert person_model.name.value == "Alice"
    assert person_model.age is None

    person_dumped = person_model.model_dump(by_alias=True, exclude_none=True)
    assert person_dumped == person_data

    class AreaModel(BaseModel):
        height: Value[float] = Field(..., prefix=example)
        length: Value[float] | None = Field(None, prefix=example)

    area_data = [
        {
            "http://www.example.org/height": [{"@value": 20}],
        }
    ]
    area_model = AreaModel.model_validate(area_data)

    assert area_model.height.value == 20.0
    assert area_model.length is None

    area_dumped = area_model.model_dump(by_alias=True, exclude_none=True)
    assert area_dumped == area_data

    example = "http://www.example.org/"

    class ProductModel(BaseModel):
        name: Value[str] = Field(..., prefix=example)
        price: Value[float] = Field(..., prefix=example)
        in_stock: Value[bool] | None = Field(None, prefix=example)

    product_data = [
        {
            "http://www.example.org/name": [{"@value": "Notebook"}],
            "http://www.example.org/price": [{"@value": 12.99}],
        }
    ]
    product_model = ProductModel.model_validate(product_data)

    assert product_model.name.value == "Notebook"
    assert product_model.price.value == 12.99
    assert product_model.in_stock is None

    product_dumped = product_model.model_dump(by_alias=True, exclude_none=True)
    assert product_dumped == product_data
