import pytest
from app.main import create_app


@pytest.fixture
def client():
    app = create_app()
    app.testing = True
    return app.test_client()


def test_status_endpoint(client):
    response = client.get("/api/status")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_create_product_success(client):
    response = client.post(
        "/api/products",
        json={"name": "Laptop", "price": 75000}
    )
    assert response.status_code == 201
    assert response.json["name"] == "Laptop"


def test_create_product_validation_error(client):
    response = client.post(
        "/api/products",
        json={"price": -10}
    )
    assert response.status_code == 400
    assert "errors" in response.json


def test_get_products(client):
    client.post(
        "/api/products",
        json={"name": "Phone", "price": 25000}
    )
    response = client.get("/api/products")
    assert response.status_code == 200
    assert isinstance(response.json, list)


def test_protected_action_rate_limit(client):
    # First 5 requests should pass
    for _ in range(5):
        res = client.post("/api/protected-action")
        assert res.status_code == 200

    # 6th request should be blocked
    res = client.post("/api/protected-action")
    assert res.status_code == 429
