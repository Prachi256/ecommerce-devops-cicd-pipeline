import pytest
from unittest.mock import MagicMock, patch
from backend.app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json["status"] == "Application is running"


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json["status"] == "healthy"


@patch("backend.app.get_db_connection")
def test_products_endpoint(mock_db_connection, client):

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_db_connection.return_value = mock_connection
    mock_connection.cursor.return_value = mock_cursor

    mock_cursor.fetchall.return_value = [
        {
            "id": 1,
            "name": "Laptop",
            "price": 50000,
            "description": "High performance laptop",
            "image": "laptop.jpg"
        }
    ]

    response = client.get("/api/products")

    assert response.status_code == 200
    assert len(response.json) == 1
    assert response.json[0]["name"] == "Laptop"

    mock_cursor.close.assert_called_once()
    mock_connection.close.assert_called_once()
