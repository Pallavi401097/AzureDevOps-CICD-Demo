import pytest
from app import app, CATALOG

client = app.test_client()


def test_home_page():
    resp = client.get("/")
    assert resp.status_code == 200
    assert "QuickCart" in resp.get_data(as_text=True)


@pytest.mark.parametrize("category", list(CATALOG.keys()))
def test_every_category_page(category):
    resp = client.get(f"/{category}")
    assert resp.status_code == 200
    first_product = CATALOG[category]["products"][0]["name"]
    assert first_product in resp.get_data(as_text=True)


def test_unknown_page_returns_404():
    assert client.get("/does-not-exist").status_code == 404


def test_api_products():
    data = client.get("/api/products").get_json()
    assert set(data.keys()) == set(CATALOG.keys())


def test_api_unknown_category():
    assert client.get("/api/products/shoes").status_code == 404


def test_health():
    assert client.get("/health").get_json()["status"] == "healthy"