import json
from pathlib import Path
from typing import Any

DATA_DIRECTORY = Path(__file__).parent.parent / "data"


def get_data(path: str | Path) -> Any:
    """Return the data from the given path as a JSON."""
    file = DATA_DIRECTORY / path
    return json.loads(file.read_text())
