from pydantic_jsonld.compact import BaseModel, Id, Value


def test_basic_ids() -> None:
    """Test basic IDs."""

    class DatasetModel(BaseModel):
        title: Value[str]
        measured_property: Value[str]
        instrument: Id
        license: Id

    dataset_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "title": "Atmospheric CO2 Measurements 2025",
        "measuredProperty": "CO2 concentration",
        "instrument": {"@id": "http://www.example.org/instrument/mauna-loa-sensor"},
        "license": {"@id": "http://www.example.org/licenses/by/4.0/"},
    }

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
        name: Value[str]
        version: Value[str]
        homepage: Id
        dependency: Id

    package_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": "jsonld-compact",
        "version": "2.3.0",
        "homepage": {"@id": "http://www.example.org/example/jsonld-compact"},
        "dependency": {"@id": "http://www.example.org/project/pydantic"},
    }

    package_model = SoftwarePackageModel.model_validate(package_data)

    assert package_model.name.value == "jsonld-compact"
    assert package_model.version.value == "2.3.0"
    assert package_model.homepage.id == "http://www.example.org/example/jsonld-compact"
    assert package_model.dependency.id == "http://www.example.org/project/pydantic"

    package_dumped = package_model.model_dump(by_alias=True, exclude_none=True)
    assert package_dumped == package_data

    class ExhibitModel(BaseModel):
        title: Value[str]
        creator: Id
        location_found: Id
        material: Value[str]

    exhibit_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "title": "Bronze Age Ritual Blade",
        "creator": {"@id": "http://www.example.org/culture/unknown-bronze-age-smith"},
        "locationFound": {"@id": "http://www.example.org/place/danube-valley"},
        "material": "Bronze",
    }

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

    class DatasetModel(BaseModel):
        title: Value[str]
        measured_property: Value[str]
        instrument: Id
        license: Id

    dataset_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "title": "Atmospheric CO2 Measurements 2025",
        "measuredProperty": "CO2 concentration",
        "instrument": {
            "@id": "http://www.example.org/instrument/mauna-loa-sensor",
            "@type": "http://www.example.org/Sensor",
        },
        "license": {
            "@id": "http://www.example.org/licenses/by/4.0/",
            "@type": "http://www.example.org/CreativeWorkLicense",
        },
    }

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
        name: Value[str]
        version: Value[str]
        homepage: Id
        dependency: Id

    package_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "name": "jsonld-compact",
        "version": "2.3.0",
        "homepage": {
            "@id": "http://www.example.org/example/jsonld-compact",
            "@type": "http://www.example.org/WebPage",
        },
        "dependency": {
            "@id": "http://www.example.org/project/pydantic",
            "@type": "http://www.example.org/SoftwareDependency",
        },
    }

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
        title: Value[str]
        creator: Id
        location_found: Id
        material: Value[str]

    exhibit_data = {
        "@context": {"@vocab": "http://www.example.org/"},
        "title": "Bronze Age Ritual Blade",
        "creator": {
            "@id": "http://www.example.org/culture/unknown-bronze-age-smith",
            "@type": "http://www.example.org/CulturalGroup",
        },
        "locationFound": {
            "@id": "http://www.example.org/place/danube-valley",
            "@type": "http://www.example.org/ArchaeologicalSite",
        },
        "material": "Bronze",
    }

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


def test_plain_ids() -> None:
    """Test plain IDs."""

    class DatasetModel(BaseModel):
        title: Value[str]
        measured_property: Value[str]
        instrument: str
        license: str

    dataset_data = {
        "@context": {
            "@vocab": "http://www.example.org/",
            "instrument": {"@type": "@id"},
            "license": {"@type": "@id"},
        },
        "title": "Atmospheric CO2 Measurements 2025",
        "measuredProperty": "CO2 concentration",
        "instrument": "http://www.example.org/instrument/mauna-loa-sensor",
        "license": "http://www.example.org/licenses/by/4.0/",
    }

    dataset_model = DatasetModel.model_validate(dataset_data)

    assert dataset_model.title.value == "Atmospheric CO2 Measurements 2025"
    assert dataset_model.measured_property.value == "CO2 concentration"
    assert (
        dataset_model.instrument == "http://www.example.org/instrument/mauna-loa-sensor"
    )
    assert dataset_model.license == "http://www.example.org/licenses/by/4.0/"

    dataset_dumped = dataset_model.model_dump(by_alias=True, exclude_none=True)
    assert dataset_dumped == dataset_data

    class SoftwarePackageModel(BaseModel):
        name: Value[str]
        version: Value[str]
        homepage: str
        dependency: str

    package_data = {
        "@context": {
            "@vocab": "http://www.example.org/",
            "homepage": {"@type": "@id"},
            "dependency": {"@type": "@id"},
        },
        "name": "jsonld-compact",
        "version": "2.3.0",
        "homepage": "http://www.example.org/example/jsonld-compact",
        "dependency": "http://www.example.org/project/pydantic",
    }

    package_model = SoftwarePackageModel.model_validate(package_data)

    assert package_model.name.value == "jsonld-compact"
    assert package_model.version.value == "2.3.0"
    assert package_model.homepage == "http://www.example.org/example/jsonld-compact"
    assert package_model.dependency == "http://www.example.org/project/pydantic"

    package_dumped = package_model.model_dump(by_alias=True, exclude_none=True)
    assert package_dumped == package_data

    class ExhibitModel(BaseModel):
        title: Value[str]
        creator: str
        location_found: str
        material: Value[str]

    exhibit_data = {
        "@context": {
            "@vocab": "http://www.example.org/",
            "creator": {"@type": "@id"},
            "locationFound": {"@type": "@id"},
        },
        "title": "Bronze Age Ritual Blade",
        "creator": "http://www.example.org/culture/unknown-bronze-age-smith",
        "locationFound": "http://www.example.org/place/danube-valley",
        "material": "Bronze",
    }

    exhibit_model = ExhibitModel.model_validate(exhibit_data)

    assert exhibit_model.title.value == "Bronze Age Ritual Blade"
    assert (
        exhibit_model.creator
        == "http://www.example.org/culture/unknown-bronze-age-smith"
    )
    assert exhibit_model.location_found == "http://www.example.org/place/danube-valley"
    assert exhibit_model.material.value == "Bronze"

    exhibit_dumped = exhibit_model.model_dump(by_alias=True, exclude_none=True)
    assert exhibit_dumped == exhibit_data


def test_limitations() -> None:
    """Test limitations."""

    class ExampleModel1(BaseModel):
        id: Id

    data_1 = {
        "@context": {
            "@vocab": "http://www.example.org/",
            "id": {"@type": "@id"},
        },
        "id": "http://www.example.org/1",
    }

    model_1 = ExampleModel1.model_validate(data_1)
    dumped_1 = model_1.model_dump(by_alias=True, exclude_none=True)

    assert dumped_1["id"] == "http://www.example.org/1"

    class ExampleModel2(BaseModel):
        id: Id

    data_2 = {
        "@context": {
            "@vocab": "http://www.example.org/",
            "id": {"@type": "@id"},
        },
        "id": {
            "@id": "http://www.example.org/1",
            "@type": "http://www.example.org/UniqueIdentifier",
        },
    }

    model_2 = ExampleModel2.model_validate(data_2)
    model_2.id = Id(id="http://www.example.org/2")
    dumped_2 = model_2.model_dump(by_alias=True, exclude_none=True)

    assert dumped_2["id"] == {"@id": "http://www.example.org/2"}

    class ExampleModel3(BaseModel):
        id: Id

    data_3 = {
        "@context": {
            "@vocab": "http://www.example.org/",
            "id": {"@type": "@id"},
        },
        "id": {
            "@id": "http://www.example.org/1",
            "@type": "http://www.example.org/UniqueIdentifier",
        },
    }

    model_3 = ExampleModel3.model_validate(data_3)
    model_3.id = Id(id="http://www.example.org/2")
    model_3.id.compact = True
    dumped_3 = model_3.model_dump(by_alias=True, exclude_none=True)

    assert dumped_3["id"] == "http://www.example.org/2"

    class ExampleModel4(BaseModel):
        id: Id

    data_4 = {
        "@context": {
            "@vocab": "http://www.example.org/",
            "id": {"@type": "@id"},
        },
        "id": {
            "@id": "http://www.example.org/1",
            "@type": "http://www.example.org/UniqueIdentifier",
        },
    }

    model_4 = ExampleModel4.model_validate(data_4)
    model_4.id = Id(id="http://www.example.org/2", compact=True)
    dumped_4 = model_4.model_dump(by_alias=True, exclude_none=True)

    assert dumped_4["id"] == "http://www.example.org/2"
