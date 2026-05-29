from unittest.mock import patch

from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


@patch("app.services.student_service.save_student")
def test_create_student(mock_save):

    mock_save.return_value = {
        "id": 1,
        "name": "John",
        "marks": 450,
        "percentage": 90.0
    }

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