def test_create_vehicle_success(client):
    response = client.post(
        "/vehicles", json={"plate": "KDA 123B", "owner": "Joseph Kiptoo"}
    )
    assert response.status_code == 201
    assert response.get_json()["plate"] == "KDA 123B"


def test_create_vehicle_missing_plate(client):
    response = client.post("/vehicles", json={"owner": "Joseph"})
    assert response.status_code == 400
    assert response.get_json()["error"] == "plate is required"


def test_create_vehicle_invalid_plate_format(client):
    response = client.post("/vehicles", json={"plate": "NOTVALID"})
    assert response.status_code == 400
    assert response.get_json()["error"] == "invalid plate format"


def test_create_duplicate_vehicle(client):
    client.post("/vehicles", json={"plate": "KDA 123B", "owner": "Joseph"})
    response = client.post("/vehicles", json={"plate": "KDA 123B", "owner": "Mary"})
    assert response.status_code == 409


def test_get_vehicle_after_creation(client):
    client.post("/vehicles", json={"plate": "KCB 456C", "owner": "Mary"})
    response = client.get("/vehicles/KCB 456C")
    assert response.status_code == 200
    assert response.get_json()["owner"] == "Mary"


def test_get_vehicle_not_found(client):
    response = client.get("/vehicles/UNKNOWN")
    assert response.status_code == 404


def test_delete_vehicle(client):
    client.post("/vehicles", json={"plate": "KDA 999Z", "owner": "Peter"})
    response = client.delete("/vehicles/KDA 999Z")
    assert response.status_code == 204

    follow_up = client.get("/vehicles/KDA 999Z")
    assert follow_up.status_code == 404


def test_delete_vehicle_not_found(client):
    response = client.delete("/vehicles/UNKNOWN")
    assert response.status_code == 404
