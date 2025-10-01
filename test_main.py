from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_cities_spain():
    """
    Test the /countries/Spain route to ensure it returns the correct list of cities for Spain.
    """
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    # Spain has one city: Seville
    assert response.json() == ["Seville"]