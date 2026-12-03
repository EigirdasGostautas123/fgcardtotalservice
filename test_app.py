from app import app


def test_health_endpoint():
    response = app.test_client().get("/health")
    assert response.status_code == 200


def test_check_requires_items_field():
    response = app.test_client().post("/check", json={})
    assert response.status_code == 400
    assert "items" in response.get_json()["error"]


def test_check_flags_each_transaction_when_card_total_is_over_limit(monkeypatch):
    monkeypatch.setenv("CARD_TOTAL_LIMIT", "8400")
    response = app.test_client().post("/check", json={"items": "5000-1234-UK,3401-1234-UK"})
    assert response.status_code == 200
    assert [r["reason"] for r in response.get_json()["results"]] == ["card total over limit"] * 2
