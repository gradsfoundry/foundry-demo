import os
import tempfile

os.environ["DATABASE_URL"] = "sqlite:///" + os.path.join(tempfile.mkdtemp(), "test.db")

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402
from main import app  # noqa: E402


def fake_charge(order_id, amount, card_number):
    """Stands in for the payments service, so these tests only test orders."""
    return {"status": "declined" if card_number == "4000000000000002" else "approved"}


main.charge = fake_charge

client = TestClient(app)
CARD = "4111111111111111"


def test_health_answers_ok():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "orders"}


def test_version():
    assert "version" in client.get("/version").json()


def test_lists_twelve_products():
    assert len(client.get("/products").json()) == 12


def test_gets_one_product():
    assert client.get("/products/1").json()["price"] == 250
    assert client.get("/products/99").status_code == 404


def test_places_and_finds_an_order():
    response = client.post("/orders", json={"product_id": 1, "quantity": 2, "card_number": CARD})
    assert response.status_code == 201
    order = response.json()
    assert order["total"] == 500
    assert order["status"] == "paid"
    assert client.get(f"/orders/{order['id']}").json() == order


def test_declined_card():
    response = client.post("/orders", json={"product_id": 1, "quantity": 1, "card_number": "4000000000000002"})
    assert response.json()["status"] == "payment declined"


def test_unknown_product_is_404():
    response = client.post("/orders", json={"product_id": 99, "quantity": 1, "card_number": CARD})
    assert response.status_code == 404


def test_quantity_must_be_positive():
    response = client.post("/orders", json={"product_id": 1, "quantity": -3, "card_number": CARD})
    assert response.status_code == 422
