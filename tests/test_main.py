from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Proyecto funcionando correctamente"

def test_get_items():
    response = client.get("/items")
    assert response.status_code == 200
    assert "items" in response.json()

def test_create_item():
    response = client.post("/items", json={"nombre": "Producto 1"})
    assert response.status_code == 200
    assert response.json()["message"] == "Item creado"

def test_update_item():
    client.post("/items", json={"nombre": "Producto inicial"})
    response = client.put("/items/0", json={"nombre": "Producto actualizado"})
    assert response.status_code == 200
    assert response.json()["message"] == "Item actualizado"

def test_delete_item():
    client.post("/items", json={"nombre": "Producto a eliminar"})
    response = client.delete("/items/0")
    assert response.status_code == 200
    assert response.json()["message"] == "Item eliminado"

