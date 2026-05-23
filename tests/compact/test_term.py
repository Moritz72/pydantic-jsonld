from pydantic_jsonld.compact import BaseModel, Context, Field, Value


def test_context_definition() -> None:
    """Test context definition."""
    article_context = {"@vocab": "http://www.example.org/"}

    class ArticleModel(BaseModel):
        context: Context = article_context

        headline: Value[str]
        author: Value[str]
        keywords: list[Value[str]]

    article_model = ArticleModel(
        headline="News of Today",
        author="Alice",
        keywords=["news", "recent"],
    )

    assert article_model.context == article_context

    report_context = "https://www.external.org"

    class WeatherReportModel(BaseModel):
        context: Context = report_context

        location: Value[str]
        temperature: Value[float]
        conditions: list[Value[str]]

    report_model = WeatherReportModel(
        location="London",
        temperature=10.5,
        conditions=["rainy", "wet"],
    )

    assert report_model.context == report_context

    track_context: list[str | dict[str, str]] = [
        "https://www.external.org",
        {
            "title": "http://example.org/title",
            "artist": "http://example.org/artist",
        },
    ]

    class MusicTrackModel(BaseModel):
        context: Context = track_context

        title: Value[str]
        artist: Value[str]
        genres: list[Value[str]]

    track_model = MusicTrackModel(
        title="My Song",
        artist="Bob",
        genres=["rock", "pop"],
    )

    assert track_model.context == track_context


def test_field_with_terms() -> None:
    """Test field with terms."""

    class SpaceMissionModel(BaseModel):
        context: Context = Field(
            default_factory=lambda: {"ex": "http://www.example.org/"}
        )

        mission_name: Value[str] = Field(..., term="ex")
        launch_vehicle: Value[str] = Field(..., term="ex")
        destination: Value[str] = Field(..., term="ex")
        crew_capacity: Value[int] = Field(..., term="ex")

    mission_data = {
        "@context": {"ex": "http://www.example.org/"},
        "ex:missionName": "Aurora VII",
        "ex:launchVehicle": "Titan Horizon Heavy",
        "ex:destination": "Europa",
        "ex:crewCapacity": 6,
    }

    mission_model = SpaceMissionModel.model_validate(mission_data)

    assert mission_model.mission_name.value == "Aurora VII"
    assert mission_model.launch_vehicle.value == "Titan Horizon Heavy"
    assert mission_model.destination.value == "Europa"
    assert mission_model.crew_capacity.value == 6

    mission_dumped = mission_model.model_dump(by_alias=True, exclude_none=True)
    assert mission_dumped == mission_data

    class FantasyCreatureModel(BaseModel):
        context: Context = Field(
            default_factory=lambda: {"ex": "http://www.example.org/"}
        )

        creature_name: Value[str] = Field(..., term="ex")
        habitat: Value[str] = Field(..., term="ex")
        magical_ability: Value[str] = Field(..., term="ex")
        wing_span_meters: Value[float] = Field(..., term="ex")

    creature_data = {
        "@context": {"ex": "http://www.example.org/"},
        "ex:creatureName": "Silverthorn Wyvern",
        "ex:habitat": "Crystal Caverns",
        "ex:magicalAbility": "Lightning Breath",
        "ex:wingSpanMeters": 14.7,
    }

    creature_model = FantasyCreatureModel.model_validate(creature_data)

    assert creature_model.creature_name.value == "Silverthorn Wyvern"
    assert creature_model.habitat.value == "Crystal Caverns"
    assert creature_model.magical_ability.value == "Lightning Breath"
    assert creature_model.wing_span_meters.value == 14.7

    creature_dumped = creature_model.model_dump(by_alias=True, exclude_none=True)
    assert creature_dumped == creature_data

    class CoffeeBlendModel(BaseModel):
        context: Context = Field(
            default_factory=lambda: {"ex": "http://www.example.org/"}
        )

        blend_name: Value[str] = Field(..., term="ex")
        roast_level: Value[str] = Field(..., term="ex")
        origin_country: Value[str] = Field(..., term="ex")
        tasting_notes: Value[str] = Field(..., term="ex")

    blend_data = {
        "@context": {"ex": "http://www.example.org/"},
        "ex:blendName": "Volcanic Sunrise",
        "ex:roastLevel": "Medium Dark",
        "ex:originCountry": "Ethiopia",
        "ex:tastingNotes": "Dark chocolate, orange peel, and jasmine",
    }

    blend_model = CoffeeBlendModel.model_validate(blend_data)

    assert blend_model.blend_name.value == "Volcanic Sunrise"
    assert blend_model.roast_level.value == "Medium Dark"
    assert blend_model.origin_country.value == "Ethiopia"
    assert blend_model.tasting_notes.value == "Dark chocolate, orange peel, and jasmine"

    blend_dumped = blend_model.model_dump(by_alias=True, exclude_none=True)
    assert blend_dumped == blend_data
