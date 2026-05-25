from __future__ import annotations

from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


def test_wallet_scan_endpoint():
    response = client.post(
        "/api/wallet/scan",
        json={"wallet_ids": ["0xABCD1234"], "use_sample_data": True},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["ok"] is True
    assert payload["result"]["enforcement"]["recommendation"] in {"ban", "flag", "monitor", "clear"}


def test_cluster_analyze_endpoint():
    response = client.post(
        "/api/cluster/analyze",
        json={"session_id": "api-cluster", "wallet_ids": ["0xABCD1234"]},
    )
    assert response.status_code == 200
    assert response.json()["result"]["wallet_clusters"]["cluster_count"] >= 0


def test_anomaly_detect_endpoint():
    response = client.post(
        "/api/anomaly/detect",
        json={"session_id": "api-anomaly", "wallet_ids": ["0xABCD1234"]},
    )
    assert response.status_code == 200
    assert "anomaly_types" in response.json()["result"]["anomalies"]


def test_abuse_score_endpoint():
    response = client.post(
        "/api/abuse/score",
        json={"session_id": "api-abuse", "wallet_ids": ["0xABCD1234"]},
    )
    assert response.status_code == 200
    assert response.json()["result"]["abuse_score"]["abuse_score"] >= 0


def test_enforce_recommend_endpoint():
    response = client.post(
        "/api/enforce/recommend",
        json={"session_id": "api-enforce", "wallet_ids": ["0xABCD1234"]},
    )
    assert response.status_code == 200
    assert "actions" in response.json()["result"]["enforcement"]
