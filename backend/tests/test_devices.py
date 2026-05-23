def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_device(client):
    payload = {
        "name": "Blood Pressure Monitor",
        "model_number": "BPM-2024",
        "manufacturer": "MedTech Inc.",
        "category": "monitoring",
        "quantity": 10,
    }
    response = client.post("/api/v1/devices/", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == payload["name"]
    assert data["id"] is not None


def test_list_devices(client):
    response = client.get("/api/v1/devices/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_device_not_found(client):
    response = client.get("/api/v1/devices/9999")
    assert response.status_code == 404
