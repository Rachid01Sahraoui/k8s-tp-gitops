"""Smoke test du endpoint GET /api/health."""

from app import app


def test_health_returns_ok():
    response = app.test_client().get("/api/health")

    assert response.status_code == 200
    assert response.get_data(as_text=True).strip() == "ok - GitOps TP8 v2"
