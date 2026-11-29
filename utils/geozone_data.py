from pathlib import Path
from uuid import uuid4

PROJECT_ROOT = Path(__file__).resolve().parents[1]
TEST_DATA_DIR = PROJECT_ROOT / "test-data"


def generate_geozone_name(shape: str) -> str:
    return f"ui-{shape}-{uuid4().hex}"


def generate_geozone_description(shape: str) -> str:
    return f"Description of {shape} geozone form"


def prepare_geozone_data(geozone_type: str) -> tuple[str, str]:
    geozone_name = generate_geozone_name(geozone_type)
    geozone_description = generate_geozone_description(geozone_type)

    return geozone_name, geozone_description


def get_test_data_path(filename: str) -> Path:
    return TEST_DATA_DIR / filename
