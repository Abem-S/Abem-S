import time
import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_success():
    response = client.get("/healthz")
    assert response.status_code == 200


def test_health_body():
    response = client.get("/healthz")
    assert response.json() == {"status": "ok"}


def test_health_content_type():
    response = client.get("/healthz")
    assert response.headers["content-type"].startswith("application/json")


def test_health_disallowed_methods():
    methods = ["post", "put", "delete", "patch"]
    for method in methods:
        request_fn = getattr(client, method)
        response = request_fn("/healthz")
        assert response.status_code == 405, f"Method {method.upper()} should return 405"
        assert response.headers["content-type"].startswith("application/json")


def test_health_latency():
    # Warmup request
    client.get("/healthz")

    start_time = time.perf_counter()
    response = client.get("/healthz")
    elapsed_ms = (time.perf_counter() - start_time) * 1000.0

    assert response.status_code == 200
    assert elapsed_ms < 100.0, f"Response time {elapsed_ms:.2f}ms exceeded 100ms SLA"
