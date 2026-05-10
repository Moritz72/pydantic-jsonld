from pydantic_jsonld.expanded import BaseModel, Field, Id, Value


def test_basic_ids() -> None:
    """Test basic IDs."""
    example = "http://www.example.org/"

    class DatasetModel(BaseModel):
        title: Value[str] = Field(..., prefix=example)
        measured_property: Value[str] = Field(..., prefix=example)
        instrument: Id = Field(..., prefix=example)
        license: Id = Field(..., prefix=example)

    dataset_data = [
        {
            "http://www.example.org/instrument": [
                {"@id": "http://www.example.org/instrument/mauna-loa-sensor"}
            ],
            "http://www.example.org/license": [
                {"@id": "http://www.example.org/licenses/by/4.0/"}
            ],
            "http://www.example.org/measuredProperty": [
                {"@value": "CO2 concentration"}
            ],
            "http://www.example.org/title": [
                {"@value": "Atmospheric CO2 Measurements 2025"}
            ],
        }
    ]

    dataset_model = DatasetModel.model_validate(dataset_data)

    assert dataset_model.title.value == "Atmospheric CO2 Measurements 2025"
    assert dataset_model.measured_property.value == "CO2 concentration"
    assert (
        dataset_model.instrument.id
        == "http://www.example.org/instrument/mauna-loa-sensor"
    )
    assert dataset_model.license.id == "http://www.example.org/licenses/by/4.0/"

    dataset_dumped = dataset_model.model_dump(by_alias=True, exclude_none=True)
    assert dataset_dumped == dataset_data

    class SoftwarePackageModel(BaseModel):
        name: Value[str] = Field(..., prefix=example)
        version: Value[str] = Field(..., prefix=example)
        homepage: Id = Field(..., prefix=example)
        dependency: Id = Field(..., prefix=example)

    package_data = [
        {
            "http://www.example.org/dependency": [
                {"@id": "http://www.example.org/project/pydantic"}
            ],
            "http://www.example.org/homepage": [
                {"@id": "http://www.example.org/example/jsonld-compact"}
            ],
            "http://www.example.org/name": [{"@value": "jsonld-compact"}],
            "http://www.example.org/version": [{"@value": "2.3.0"}],
        }
    ]

    package_model = SoftwarePackageModel.model_validate(package_data)

    assert package_model.name.value == "jsonld-compact"
    assert package_model.version.value == "2.3.0"
    assert package_model.homepage.id == "http://www.example.org/example/jsonld-compact"
    assert package_model.dependency.id == "http://www.example.org/project/pydantic"

    package_dumped = package_model.model_dump(by_alias=True, exclude_none=True)
    assert package_dumped == package_data

    class ExhibitModel(BaseModel):
        title: Value[str] = Field(..., prefix=example)
        creator: Id = Field(..., prefix=example)
        location_found: Id = Field(..., prefix=example)
        material: Value[str] = Field(..., prefix=example)

    exhibit_data = [
        {
            "http://www.example.org/creator": [
                {"@id": "http://www.example.org/culture/unknown-bronze-age-smith"}
            ],
            "http://www.example.org/locationFound": [
                {"@id": "http://www.example.org/place/danube-valley"}
            ],
            "http://www.example.org/material": [{"@value": "Bronze"}],
            "http://www.example.org/title": [{"@value": "Bronze Age Ritual Blade"}],
        }
    ]

    exhibit_model = ExhibitModel.model_validate(exhibit_data)

    assert exhibit_model.title.value == "Bronze Age Ritual Blade"
    assert (
        exhibit_model.creator.id
        == "http://www.example.org/culture/unknown-bronze-age-smith"
    )
    assert (
        exhibit_model.location_found.id == "http://www.example.org/place/danube-valley"
    )
    assert exhibit_model.material.value == "Bronze"

    exhibit_dumped = exhibit_model.model_dump(by_alias=True, exclude_none=True)
    assert exhibit_dumped == exhibit_data


def test_complex_ids() -> None:
    """Test complex IDs."""
    example = "http://www.example.org/"

    class DatasetModel(BaseModel):
        title: Value[str] = Field(..., prefix=example)
        measured_property: Value[str] = Field(..., prefix=example)
        instrument: Id = Field(..., prefix=example)
        license: Id = Field(..., prefix=example)

    dataset_data = [
        {
            "http://www.example.org/instrument": [
                {
                    "@id": "http://www.example.org/instrument/mauna-loa-sensor",
                    "@type": ["http://www.example.org/Sensor"],
                }
            ],
            "http://www.example.org/license": [
                {
                    "@id": "http://www.example.org/licenses/by/4.0/",
                    "@type": ["http://www.example.org/CreativeWorkLicense"],
                }
            ],
            "http://www.example.org/measuredProperty": [
                {"@value": "CO2 concentration"}
            ],
            "http://www.example.org/title": [
                {"@value": "Atmospheric CO2 Measurements 2025"}
            ],
        }
    ]

    dataset_model = DatasetModel.model_validate(dataset_data)

    assert dataset_model.title.value == "Atmospheric CO2 Measurements 2025"
    assert dataset_model.measured_property.value == "CO2 concentration"
    assert (
        dataset_model.instrument.id
        == "http://www.example.org/instrument/mauna-loa-sensor"
    )
    assert dataset_model.instrument.type == "http://www.example.org/Sensor"
    assert dataset_model.license.id == "http://www.example.org/licenses/by/4.0/"
    assert dataset_model.license.type == "http://www.example.org/CreativeWorkLicense"

    dataset_dumped = dataset_model.model_dump(by_alias=True, exclude_none=True)
    assert dataset_dumped == dataset_data

    class SoftwarePackageModel(BaseModel):
        name: Value[str] = Field(..., prefix=example)
        version: Value[str] = Field(..., prefix=example)
        homepage: Id = Field(..., prefix=example)
        dependency: Id = Field(..., prefix=example)

    package_data = [
        {
            "http://www.example.org/dependency": [
                {
                    "@id": "http://www.example.org/project/pydantic",
                    "@type": ["http://www.example.org/SoftwareDependency"],
                }
            ],
            "http://www.example.org/homepage": [
                {
                    "@id": "http://www.example.org/example/jsonld-compact",
                    "@type": ["http://www.example.org/WebPage"],
                }
            ],
            "http://www.example.org/name": [{"@value": "jsonld-compact"}],
            "http://www.example.org/version": [{"@value": "2.3.0"}],
        }
    ]

    package_model = SoftwarePackageModel.model_validate(package_data)

    assert package_model.name.value == "jsonld-compact"
    assert package_model.version.value == "2.3.0"
    assert package_model.homepage.id == "http://www.example.org/example/jsonld-compact"
    assert package_model.homepage.type == "http://www.example.org/WebPage"
    assert package_model.dependency.id == "http://www.example.org/project/pydantic"
    assert package_model.dependency.type == "http://www.example.org/SoftwareDependency"

    package_dumped = package_model.model_dump(by_alias=True, exclude_none=True)
    assert package_dumped == package_data

    class ExhibitModel(BaseModel):
        title: Value[str] = Field(..., prefix=example)
        creator: Id = Field(..., prefix=example)
        location_found: Id = Field(..., prefix=example)
        material: Value[str] = Field(..., prefix=example)

    exhibit_data = [
        {
            "http://www.example.org/creator": [
                {
                    "@id": "http://www.example.org/culture/unknown-bronze-age-smith",
                    "@type": ["http://www.example.org/CulturalGroup"],
                }
            ],
            "http://www.example.org/locationFound": [
                {
                    "@id": "http://www.example.org/place/danube-valley",
                    "@type": ["http://www.example.org/ArchaeologicalSite"],
                }
            ],
            "http://www.example.org/material": [{"@value": "Bronze"}],
            "http://www.example.org/title": [{"@value": "Bronze Age Ritual Blade"}],
        }
    ]

    exhibit_model = ExhibitModel.model_validate(exhibit_data)

    assert exhibit_model.title.value == "Bronze Age Ritual Blade"
    assert (
        exhibit_model.creator.id
        == "http://www.example.org/culture/unknown-bronze-age-smith"
    )
    assert exhibit_model.creator.type == "http://www.example.org/CulturalGroup"
    assert (
        exhibit_model.location_found.id == "http://www.example.org/place/danube-valley"
    )
    assert (
        exhibit_model.location_found.type == "http://www.example.org/ArchaeologicalSite"
    )
    assert exhibit_model.material.value == "Bronze"

    exhibit_dumped = exhibit_model.model_dump(by_alias=True, exclude_none=True)
    assert exhibit_dumped == exhibit_data
