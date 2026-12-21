from app.app import app


def test_root():
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert "1.1.0-Ree" in response.get_data(as_text=True)


def test_health():
    client = app.test_client()
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"
