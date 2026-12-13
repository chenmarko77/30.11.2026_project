from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

from fastapi.testclient import TestClient
from main import app

client = TestClient(app)
number_app_spec = spec_from_file_location(
    "number_app", Path(__file__).with_name("app.py")
)
if number_app_spec is None or number_app_spec.loader is None:
    raise ImportError("Could not load app.py for the /number route test")
number_app_module = module_from_spec(number_app_spec)
number_app_spec.loader.exec_module(number_app_module)
number_client = TestClient(number_app_module.app)

def test_home_page_returns_html():
    response = client.get("/")

    assert response.status_code == 200
    assert response.headers["content-type"].startswith("text/html")
    assert "Loot Exchange API" in response.text


def test_number_rejects_negative_value():
    response = number_client.get("/number", params={"number": -1})

    assert response.status_code == 422


def test_square_of_two_is_four():
    response = number_client.get("/square/2")

    assert response.status_code == 200
    assert response.json() == {"square": 4}