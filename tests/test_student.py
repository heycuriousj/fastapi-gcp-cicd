from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root():

    response = client.get("/")

    assert response.status_code == 200

    assert response.json() == {
        "message": "FastAPI is running"
    }


def test_create_student():

    payload = {
        "id": 1,
        "name": "John",
        "marks": 450
    }

    response = client.post(
        "/students",
        json=payload
    )

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "John"

    assert data["percentage"] == 90.0