import json
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_DIR = REPO_ROOT / "openapi_schemas"


@pytest.fixture(scope="session")
def repo_root() -> Path:
    return REPO_ROOT


@pytest.fixture(scope="session")
def load_schema():
    """Load the fixed OpenAPI schema a version's SDK was generated from."""
    cache: dict[str, dict] = {}

    def load(version: str) -> dict:
        if version not in cache:
            path = SCHEMA_DIR / f"vbr_rest_{version}_fixed.json"
            with path.open(encoding="utf-8") as fh:
                cache[version] = json.load(fh)
        return cache[version]

    return load
