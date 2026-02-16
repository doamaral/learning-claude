import uuid


def test_uuid_returns_valid_v4(client):
    response = client.get("/uuid")
    assert response.status_code == 200
    data = response.json()
    assert "uuid" in data
    parsed = uuid.UUID(data["uuid"])
    assert parsed.version == 4


def test_uuid_is_unique(client):
    r1 = client.get("/uuid").json()["uuid"]
    r2 = client.get("/uuid").json()["uuid"]
    assert r1 != r2
