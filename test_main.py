from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_accueil():
    response = client.get("/")
    assert response.status_code == 200

    data = response.json()
    assert data["prenom"] == "Baye Cheikh"
    assert data["nom"] == "Ndiaye"
    assert data["version"] == "9.9.9"

def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}
