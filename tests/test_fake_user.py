import uuid

from app.resources import DEFAULT_QUOTES, QUOTES


def _assert_fake_user_structure(data):
    assert "id" in data
    assert "prefix" in data
    assert "full_name" in data
    assert "job" in data
    assert "quote" in data
    assert "locale" in data
    addr = data["address"]
    assert "street" in addr
    assert "number" in addr
    assert "city" in addr
    assert "state" in addr
    assert "zip_code" in addr
    assert "country" in addr


def test_fake_user_male_default_locale(client):
    response = client.post("/fake-user", json={"sex": "male"})
    assert response.status_code == 200
    data = response.json()
    assert data["sex"] == "male"
    assert data["locale"] == "pt_BR"
    assert data["prefix"] in ("Sr.", "Dr.", "Prof.")
    assert "neighborhood" in data["address"]
    assert data["address"]["country"] == "Brasil"
    _assert_fake_user_structure(data)


def test_fake_user_female_default_locale(client):
    response = client.post("/fake-user", json={"sex": "female"})
    assert response.status_code == 200
    data = response.json()
    assert data["sex"] == "female"
    assert data["prefix"] in ("Sra.", "Dra.", "Profa.")
    _assert_fake_user_structure(data)


def test_fake_user_en_us_locale(client):
    response = client.post("/fake-user", json={"sex": "male", "locale": "en_US"})
    assert response.status_code == 200
    data = response.json()
    assert data["locale"] == "en_US"
    assert data["prefix"] in ("Mr.", "Dr.", "Prof.")
    assert data["address"]["country"] == "United States"
    assert data["address"]["neighborhood"] is None
    _assert_fake_user_structure(data)


def test_fake_user_es_locale(client):
    response = client.post("/fake-user", json={"sex": "female", "locale": "es"})
    assert response.status_code == 200
    data = response.json()
    assert data["locale"] == "es"
    assert data["prefix"] in ("Sra.", "Dra.", "Profa.")
    assert data["address"]["country"] == "España"
    _assert_fake_user_structure(data)


def test_fake_user_fr_locale(client):
    response = client.post("/fake-user", json={"sex": "male", "locale": "fr_FR"})
    assert response.status_code == 200
    data = response.json()
    assert data["locale"] == "fr_FR"
    assert data["prefix"] in ("M.", "Dr.", "Prof.")
    assert data["address"]["country"] == "France"
    _assert_fake_user_structure(data)


def test_fake_user_ja_jp_locale(client):
    response = client.post("/fake-user", json={"sex": "female", "locale": "ja_JP"})
    assert response.status_code == 200
    data = response.json()
    assert data["locale"] == "ja_JP"
    assert data["prefix"] in ("様", "先生", "氏")
    assert data["quote"] in QUOTES["ja_JP"]
    _assert_fake_user_structure(data)


def test_fake_user_de_de_locale(client):
    response = client.post("/fake-user", json={"sex": "male", "locale": "de_DE"})
    assert response.status_code == 200
    data = response.json()
    assert data["locale"] == "de_DE"
    assert data["prefix"] in ("Herr", "Dr.", "Prof.")
    assert data["address"]["country"] == "Deutschland"
    assert data["quote"] in QUOTES["de_DE"]
    _assert_fake_user_structure(data)


def test_fake_user_it_it_locale(client):
    response = client.post("/fake-user", json={"sex": "female", "locale": "it_IT"})
    assert response.status_code == 200
    data = response.json()
    assert data["locale"] == "it_IT"
    assert data["prefix"] in ("Sig.ra", "Dott.ssa", "Prof.ssa")
    assert data["address"]["country"] == "Italia"
    assert data["quote"] in QUOTES["it_IT"]
    _assert_fake_user_structure(data)


def test_fake_user_unknown_locale_uses_defaults(client):
    response = client.post("/fake-user", json={"sex": "female", "locale": "sv_SE"})
    assert response.status_code == 200
    data = response.json()
    assert data["locale"] == "sv_SE"
    assert data["prefix"] in ("Mr.", "Ms.", "Dr.", "Prof.")
    quote = data["quote"]
    assert quote in DEFAULT_QUOTES
    _assert_fake_user_structure(data)


def test_fake_user_invalid_locale_format(client):
    response = client.post("/fake-user", json={"sex": "male", "locale": "invalid"})
    assert response.status_code == 422


def test_fake_user_invalid_locale_format_numbers(client):
    response = client.post("/fake-user", json={"sex": "male", "locale": "12_34"})
    assert response.status_code == 422


def test_fake_user_unsupported_locale(client):
    response = client.post("/fake-user", json={"sex": "male", "locale": "xx_XX"})
    assert response.status_code == 400
    assert "Unsupported locale" in response.json()["detail"]


def test_fake_user_invalid_sex(client):
    response = client.post("/fake-user", json={"sex": "other"})
    assert response.status_code == 422


def test_fake_user_missing_sex(client):
    response = client.post("/fake-user", json={})
    assert response.status_code == 422


def test_fake_user_quote_has_text_and_author(client):
    response = client.post("/fake-user", json={"sex": "male"})
    data = response.json()
    quote = data["quote"]
    assert "text" in quote
    assert "author" in quote
    assert quote in QUOTES["pt_BR"]


def test_fake_user_id_is_valid_uuid(client):
    response = client.post("/fake-user", json={"sex": "female"})
    data = response.json()
    parsed = uuid.UUID(data["id"])
    assert parsed.version == 4
