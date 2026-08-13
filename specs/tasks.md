# Implementation Tasks: GET /healthz Endpoint

This task list breaks down the implementation of the `GET /healthz` endpoint into actionable, incremental steps based on [spec.md](file:///workspace/specs/spec.md) and [design.md](file:///workspace/specs/design.md).

---

## Phase 1: Environment & Project Setup

- [x] **Task 1: Create `requirements.txt`**
  - Define project dependencies including `fastapi`, `uvicorn[standard]`, `pytest`, and `httpx`.
  - Target file: [requirements.txt](file:///workspace/requirements.txt)
  - Verification: Run dependency installation step (`pip install -r requirements.txt`).

- [x] **Task 2: Initialize Directory & Module Structure**
  - Create package directories and `__init__.py` files:
    - `app/`
    - `app/__init__.py`
    - `app/api/`
    - `app/api/__init__.py`
    - `tests/`
    - `tests/__init__.py`
  - Target files:
    - [app/\_\_init\_\_.py](file:///workspace/app/__init__.py)
    - [app/api/\_\_init\_\_.py](file:///workspace/app/api/__init__.py)
    - [tests/\_\_init\_\_.py](file:///workspace/tests/__init__.py)
  - Verification: Confirm directory tree matches the layout in [design.md](file:///workspace/specs/design.md#4-proposed-file-paths--project-layout).

---

## Phase 2: Core API Implementation

- [x] **Task 3: Implement Health Router Handler (`app/api/health.py`)**
  - Define Pydantic response schema `HealthResponse` with `status: str = "ok"`.
  - Create `APIRouter` and add `GET /healthz` route handler `get_health()`.
  - Ensure response code is `200 OK` and returns JSON payload `{"status": "ok"}` with `Content-Type: application/json`.
  - Target file: [app/api/health.py](file:///workspace/app/api/health.py)
  - Verification: Code review & syntax check for router definition.

- [x] **Task 4: Wire Application Entrypoint (`app/main.py`)**
  - Instantiate FastAPI app (`app = FastAPI(...)`).
  - Include health router from `app.api.health`.
  - Target file: [app/main.py](file:///workspace/app/main.py)
  - Verification: Verify app instance loads cleanly without import errors.

---

## Phase 3: Automated Test Suite

- [x] **Task 5: Implement Functional & Header Tests (`tests/test_health.py`)**
  - Create test cases using FastAPI `TestClient` / `httpx.AsyncClient`:
    - `test_health_success()`: Verify `GET /healthz` returns status `200 OK`.
    - `test_health_body()`: Verify response body JSON is strictly `{"status": "ok"}`.
    - `test_health_content_type()`: Verify header `Content-Type` is `application/json`.
  - Target file: [tests/test_health.py](file:///workspace/tests/test_health.py)
  - Verification: Run `pytest tests/test_health.py` and confirm pass.

- [x] **Task 6: Implement Disallowed HTTP Method Tests (`tests/test_health.py`)**
  - Add test case `test_health_disallowed_methods()`:
    - Send `POST`, `PUT`, `DELETE`, `PATCH` requests to `/healthz`.
    - Verify each returns `405 Method Not Allowed` with `Content-Type: application/json`.
  - Target file: [tests/test_health.py](file:///workspace/tests/test_health.py)
  - Verification: Run `pytest tests/test_health.py` and confirm all method restriction checks pass.

- [x] **Task 7: Implement Latency SLA Benchmark Test (`tests/test_health.py`)**
  - Add test case `test_health_latency()`:
    - Measure execution time for `GET /healthz`.
    - Assert response time is strictly under 100ms.
  - Target file: [tests/test_health.py](file:///workspace/tests/test_health.py)
  - Verification: Run `pytest tests/test_health.py` and confirm latency benchmark passes.

---

## Phase 4: Final Verification & Validation

- [x] **Task 8: Run Complete Test Suite**
  - Execute full test suite using `pytest`.
  - Target file: [tests/test_health.py](file:///workspace/tests/test_health.py)
  - Verification: All test cases pass with zero failures or errors.

- [x] **Task 9: Live Server Verification**
  - Start ASGI server via Uvicorn (`uvicorn app.main:app`).
  - Perform live request verification against `http://127.0.0.1:8000/healthz`.
  - Verification: Live `200 OK` response with `{"status": "ok"}` payload.

