from pydantic_jsonld.compact import BaseModel, Value


def test_basic_lists() -> None:
    """Test basic lists."""

    class BookModel(BaseModel):
        title: Value[str]
        pages: Value[int]
        authors: list[Value[str]]

    book_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "title": {
            "@value": "Semantic Web Basics",
            "@language": "en",
        },
        "pages": 320,
        "authors": [
            "Alice Smith",
            "Bob Johnson",
        ],
    }

    book_model = BookModel.model_validate(book_data)

    assert book_model.title.value == "Semantic Web Basics"
    assert book_model.pages.value == 320
    assert book_model.authors[0].value == "Alice Smith"
    assert book_model.authors[1].value == "Bob Johnson"

    dumped = book_model.model_dump(by_alias=True, exclude_none=True)
    assert dumped == book_data

    class SensorDeviceModel(BaseModel):
        id: Value[str]
        temperature: Value[float]
        alerts: list[Value[str]]

    sensor_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "id": "sensor-42",
        "temperature": 21.5,
        "alerts": [
            "battery-low",
            "calibration-required",
        ],
    }

    sensor_model = SensorDeviceModel.model_validate(sensor_data)

    assert sensor_model.id.value == "sensor-42"
    assert sensor_model.temperature.value == 21.5
    assert sensor_model.alerts[0].value == "battery-low"
    assert sensor_model.alerts[1].value == "calibration-required"

    sensor_dumped = sensor_model.model_dump(by_alias=True, exclude_none=True)
    assert sensor_dumped == sensor_data

    class EventModel(BaseModel):
        name: Value[str]
        attendees: Value[int]
        tags: list[Value[str]]

    event_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": {"@value": "AI Conference 2026", "@language": "en"},
        "attendees": 1500,
        "tags": [
            "ai",
            "machine-learning",
            "semantic-web",
        ],
    }

    event_model = EventModel.model_validate(event_data)

    assert event_model.name.value == "AI Conference 2026"
    assert event_model.attendees.value == 1500
    assert event_model.tags[0].value == "ai"
    assert event_model.tags[1].value == "machine-learning"
    assert event_model.tags[2].value == "semantic-web"

    event_dumped = event_model.model_dump(by_alias=True, exclude_none=True)
    assert event_dumped == event_data


def test_single_element_lists() -> None:
    """Test single-element lists."""

    class BookModel(BaseModel):
        title: Value[str]
        pages: Value[int]
        authors: list[Value[str]]

    book_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "title": {
            "@value": "Semantic Web Basics",
            "@language": "en",
        },
        "pages": 320,
        "authors": "Alice Smith",
    }

    book_model = BookModel.model_validate(book_data)

    assert book_model.title.value == "Semantic Web Basics"
    assert book_model.pages.value == 320
    assert book_model.authors[0].value == "Alice Smith"

    book_dumped = book_model.model_dump(by_alias=True, exclude_none=True)
    assert book_dumped == book_data

    class SensorDeviceModel(BaseModel):
        id: Value[str]
        temperature: Value[float]
        alerts: list[Value[str]]

    sensor_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "id": "sensor-42",
        "temperature": 21.5,
        "alerts": "battery-low",
    }

    sensor_model = SensorDeviceModel.model_validate(sensor_data)

    assert sensor_model.id.value == "sensor-42"
    assert sensor_model.temperature.value == 21.5
    assert sensor_model.alerts[0].value == "battery-low"

    sensor_dumped = sensor_model.model_dump(by_alias=True, exclude_none=True)
    assert sensor_dumped == sensor_data

    class EventModel(BaseModel):
        name: Value[str]
        attendees: Value[int]
        tags: list[Value[str]]

    event_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": {
            "@value": "AI Conference 2026",
            "@language": "en",
        },
        "attendees": 1500,
        "tags": "ai",
    }

    event_model = EventModel.model_validate(event_data)

    assert event_model.name.value == "AI Conference 2026"
    assert event_model.attendees.value == 1500
    assert event_model.tags[0].value == "ai"

    event_dumped = event_model.model_dump(by_alias=True, exclude_none=True)
    assert event_dumped == event_data


def test_single_element_lists_no_collapse() -> None:
    """Test single-element lists (no collapse)."""

    class BookModel(BaseModel):
        title: Value[str]
        pages: Value[int]
        authors: list[Value[str]]

    book_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "title": {
            "@value": "Semantic Web Basics",
            "@language": "en",
        },
        "pages": 320,
        "authors": [
            "Alice Smith",
        ],
    }

    book_model = BookModel.model_validate(book_data)

    assert book_model.title.value == "Semantic Web Basics"
    assert book_model.pages.value == 320
    assert book_model.authors[0].value == "Alice Smith"

    book_dumped = book_model.model_dump(
        by_alias=True,
        exclude_none=True,
        context={"compact_arrays": False},
    )
    assert book_dumped == book_data

    class SensorDeviceModel(BaseModel):
        id: Value[str]
        temperature: Value[float]
        alerts: list[Value[str]]

    sensor_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "id": "sensor-42",
        "temperature": 21.5,
        "alerts": [
            "battery-low",
        ],
    }

    sensor_model = SensorDeviceModel.model_validate(sensor_data)

    assert sensor_model.id.value == "sensor-42"
    assert sensor_model.temperature.value == 21.5
    assert sensor_model.alerts[0].value == "battery-low"

    sensor_dumped = sensor_model.model_dump(
        by_alias=True,
        exclude_none=True,
        context={"compact_arrays": False},
    )
    assert sensor_dumped == sensor_data

    class EventModel(BaseModel):
        name: Value[str]
        attendees: Value[int]
        tags: list[Value[str]]

    event_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": {
            "@value": "AI Conference 2026",
            "@language": "en",
        },
        "attendees": 1500,
        "tags": [
            "ai",
        ],
    }

    event_model = EventModel.model_validate(event_data)

    assert event_model.name.value == "AI Conference 2026"
    assert event_model.attendees.value == 1500
    assert event_model.tags[0].value == "ai"

    event_dumped = event_model.model_dump(
        by_alias=True,
        exclude_none=True,
        context={"compact_arrays": False},
    )
    assert event_dumped == event_data
