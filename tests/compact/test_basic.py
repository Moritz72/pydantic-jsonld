from pydantic_jsonld.compact import BaseModel, Value


def test_simple_usage() -> None:
    """Test simple usage."""

    class PersonModel(BaseModel):
        name: Value[str]
        age: Value[int]

    person_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": "Alice",
        "age": 30,
    }
    person_model = PersonModel.model_validate(person_data)

    assert person_model.name.value == "Alice"
    assert person_model.age.value == 30

    person_dumped = person_model.model_dump(by_alias=True, exclude_none=True)
    assert person_dumped == person_data

    class AreaModel(BaseModel):
        height: Value[float]
        length: Value[float]

    area_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "height": 20.0,
        "length": 10.0,
    }
    area_model = AreaModel.model_validate(area_data)

    assert area_model.height.value == 20.0
    assert area_model.length.value == 10.0

    area_dumped = area_model.model_dump(by_alias=True, exclude_none=True)
    assert area_dumped == area_data

    class ProductModel(BaseModel):
        name: Value[str]
        price: Value[float]
        in_stock: Value[bool]

    product_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": "Notebook",
        "price": 12.99,
        "inStock": False,
    }
    product_model = ProductModel.model_validate(product_data)

    assert product_model.name.value == "Notebook"
    assert product_model.price.value == 12.99
    assert product_model.in_stock.value is False

    product_dumped = product_model.model_dump(by_alias=True, exclude_none=True)
    assert product_dumped == product_data


def test_complex_values() -> None:
    """Test complex values."""

    class PersonModel(BaseModel):
        name: Value[str]
        age: Value[int]

    person_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": {
            "@value": "Alice",
            "@language": "en",
        },
        "age": {
            "@value": 30,
            "@type": "http://www.w3.org/2001/XMLSchema#integer",
        },
    }
    person_model = PersonModel.model_validate(person_data)

    assert person_model.name.value == "Alice"
    assert person_model.name.language == "en"
    assert person_model.age.value == 30
    assert person_model.age.type == "http://www.w3.org/2001/XMLSchema#integer"

    person_dumped = person_model.model_dump(by_alias=True, exclude_none=True)
    assert person_dumped == person_data

    class AreaModel(BaseModel):
        height: Value[float]
        length: Value[float]

    area_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "height": {
            "@value": 20.0,
            "@type": "http://www.w3.org/2001/XMLSchema#double",
        },
        "length": {
            "@value": 10.0,
            "@type": "http://www.w3.org/2001/XMLSchema#double",
        },
    }
    area_model = AreaModel.model_validate(area_data)

    assert area_model.height.value == 20.0
    assert area_model.height.type == "http://www.w3.org/2001/XMLSchema#double"
    assert area_model.length.value == 10.0
    assert area_model.length.type == "http://www.w3.org/2001/XMLSchema#double"

    area_dumped = area_model.model_dump(by_alias=True, exclude_none=True)
    assert area_dumped == area_data

    class ProductModel(BaseModel):
        name: Value[str]
        price: Value[float]
        in_stock: Value[bool]

    product_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": {
            "@value": "Notebook",
            "@language": "en",
        },
        "price": {
            "@value": 12.99,
            "@type": "http://www.w3.org/2001/XMLSchema#decimal",
        },
        "inStock": {
            "@value": False,
            "@type": "http://www.w3.org/2001/XMLSchema#boolean",
        },
    }
    product_model = ProductModel.model_validate(product_data)

    assert product_model.name.value == "Notebook"
    assert product_model.name.language == "en"
    assert product_model.price.value == 12.99
    assert product_model.price.type == "http://www.w3.org/2001/XMLSchema#decimal"
    assert product_model.in_stock.value is False
    assert product_model.in_stock.type == "http://www.w3.org/2001/XMLSchema#boolean"

    product_dumped = product_model.model_dump(by_alias=True, exclude_none=True)
    assert product_dumped == product_data


def test_plain_values() -> None:
    """Test plain values."""

    class PersonModel(BaseModel):
        name: str
        age: int

    person_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": "Alice",
        "age": 30,
    }
    person_model = PersonModel.model_validate(person_data)

    assert person_model.name == "Alice"
    assert person_model.age == 30

    person_dumped = person_model.model_dump(by_alias=True, exclude_none=True)
    assert person_dumped == person_data

    class AreaModel(BaseModel):
        height: float
        length: float

    area_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "height": 20.0,
        "length": 10.0,
    }
    area_model = AreaModel.model_validate(area_data)

    assert area_model.height == 20.0
    assert area_model.length == 10.0

    area_dumped = area_model.model_dump(by_alias=True, exclude_none=True)
    assert area_dumped == area_data

    class ProductModel(BaseModel):
        name: str
        price: float
        in_stock: bool

    product_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": "Notebook",
        "price": 12.99,
        "inStock": False,
    }
    product_model = ProductModel.model_validate(product_data)

    assert product_model.name == "Notebook"
    assert product_model.price == 12.99
    assert product_model.in_stock is False

    product_dumped = product_model.model_dump(by_alias=True, exclude_none=True)
    assert product_dumped == product_data


def test_optional_properties() -> None:
    """Test optional properties."""

    class PersonModel(BaseModel):
        name: Value[str]
        age: Value[int] | None = None

    person_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": "Alice",
    }
    person_model = PersonModel.model_validate(person_data)

    assert person_model.name.value == "Alice"
    assert person_model.age is None

    person_dumped = person_model.model_dump(by_alias=True, exclude_none=True)
    assert person_dumped == person_data

    class AreaModel(BaseModel):
        height: Value[float]
        length: Value[float] | None = None

    area_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "height": 20.0,
    }
    area_model = AreaModel.model_validate(area_data)

    assert area_model.height.value == 20.0
    assert area_model.length is None

    area_dumped = area_model.model_dump(by_alias=True, exclude_none=True)
    assert area_dumped == area_data

    class ProductModel(BaseModel):
        name: Value[str]
        price: Value[float]
        in_stock: Value[bool] | None = None

    production_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": "Notebook",
        "price": 12.99,
    }
    production_model = ProductModel.model_validate(production_data)

    assert production_model.name.value == "Notebook"
    assert production_model.price.value == 12.99
    assert production_model.in_stock is None

    production_dumped = production_model.model_dump(by_alias=True, exclude_none=True)
    assert production_dumped == production_data
