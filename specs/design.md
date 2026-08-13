# Technical Design Document: GET /healthz Endpoint

## 1. Overview & Objectives

This document details the architecture, file layout, component boundaries, and implementation plan for adding a lightweight HTTP `GET /healthz` endpoint. The endpoint serves as a liveness probe for infrastructure monitoring systems, orchestrators (e.g., Kubernetes), and load balancers.

### Primary Objectives
- **Liveness Probe Response**: Return an HTTP `200 OK` with JSON `{"status": "ok"}` when the service is alive and healthy.
- **Strict Method Control**: Restrict access to `GET` requests; return `405 Method Not Allowed` for `POST`, `PUT`, `DELETE`, `PATCH`, or other HTTP verbs.
- **Low Latency (<100ms SLA)**: Ensure immediate execution without blocking calls or heavy I/O operations.
- **Clean Architecture**: Isolate health check logic within dedicated API module boundaries to facilitate maintainability and testing.

---

## 2. Architecture & Technology Stack

### 2.1 Technology Selection
- **Framework**: **FastAPI** (Python 3.10+) for lightweight, high-performance asynchronous HTTP routing.
- **ASGI Server**: **Uvicorn** for fast non-blocking event loop handling.
- **Testing Suite**: **Pytest** with **HTTPX** / **TestClient** for functional, boundary, and performance regression testing.

### 2.2 System Architecture & Component Diagram

```
                 +-----------------------------------+
                 |    Load Balancer / K8s Probe      |
                 +-----------------------------------+
                                   |
                         HTTP GET /healthz
                                   v
                 +-----------------------------------+
                 |          Uvicorn / FastAPI        |
                 |             (ASGI App)            |
                 +-----------------------------------+
                                   |
                    +--------------+--------------+
                    |                             |
             [GET Request]                 [Non-GET Request]
                    |                             |
                    v                             v
   +---------------------------------+  +---------------------------------+
   |      Health Router Handler      |  |     FastAPI Router / 405       |
   |     `app/api/health.py`         |  |        Method Handler          |
   +---------------------------------+  +---------------------------------+
                    |                             |
                    v                             v
           200 OK + JSON Payload         405 Method Not Allowed + JSON
            `{"status": "ok"}`               `{"detail": "..."}`
```

### 2.3 Request Execution Flow
1. Incoming HTTP request hits the FastAPI router.
2. The router matches path `/healthz`.
3. If method is `GET`:
   - Route handler `get_health()` executes.
   - Returns a `200 OK` response with header `Content-Type: application/json` and body `{"status": "ok"}`.
4. If method is `POST`, `PUT`, `DELETE`, `PATCH`, etc.:
   - FastAPI automatically traps the disallowed verb and returns `405 Method Not Allowed` with `Content-Type: application/json`.

---

## 3. API & Component Boundaries

### 3.1 Endpoint Specifications

| Property | Description |
| --- | --- |
| **Path** | `/healthz` |
| **Allowed Method** | `GET` |
| **Response Code (Success)** | `200 OK` |
| **Response Code (Method Error)**| `405 Method Not Allowed` |
| **Response Content-Type** | `application/json` |

### 3.2 Response Schemas

#### 3.2.1 Success Response (`GET /healthz`)
- **HTTP Status**: `200 OK`
- **Headers**: `Content-Type: application/json`
- **Body Payload**:
```json
{
  "status": "ok"
}
```

#### 3.2.2 Disallowed Method Response (`POST|PUT|DELETE /healthz`)
- **HTTP Status**: `405 Method Not Allowed`
- **Headers**: `Content-Type: application/json`
- **Body Payload**:
```json
{
  "detail": "Method Not Allowed"
}
```

### 3.3 SLA & Non-Blocking Design Constraints
- Zero database queries, external network requests, or file I/O operations inside `GET /healthz`.
- Constant memory allocation for response payload.
- Guaranteed execution response latency $< 10$ milliseconds (well within the required 100ms threshold).

---

## 4. Proposed File Paths & Project Layout

```
.
├── app/
│   ├── __init__.py
│   ├── main.py              # Application entrypoint & router assembly
│   └── api/
│       ├── __init__.py
│       └── health.py        # Healthz endpoint route handler
├── tests/
│   ├── __init__.py
│   └── test_health.py       # Unit, HTTP status, and latency test suite
├── specs/
│   ├── spec.md              # Functional specification
│   └── design.md            # Technical design plan (this document)
├── requirements.txt         # Project dependencies
└── README.md
```

### 4.1 File Details & Responsibilities

1. **`app/api/health.py`**
   - Defines `APIRouter(prefix="")`.
   - Implements `@router.get("/healthz", response_model=HealthResponse)`.
   - Defines Pydantic schema `HealthResponse` for structured response validation.

2. **`app/main.py`**
   - Instantiates `FastAPI` app.
   - Includes `health_router` into the application pipeline.

3. **`tests/test_health.py`**
   - Asserts `GET /healthz` returns `200 OK` and `{"status": "ok"}`.
   - Asserts `Content-Type` header equals `application/json`.
   - Asserts `POST`, `PUT`, `DELETE`, `PATCH` requests to `/healthz` return `405 Method Not Allowed`.
   - Benchmarks response latency to ensure SLA $< 100\text{ms}$.

4. **`requirements.txt`**
   - Specifies dependencies: `fastapi`, `uvicorn[standard]`, `pytest`, `httpx`.

---

## 5. Implementation Milestones & Verification Strategy

### 5.1 Step-by-Step Implementation Sequence

1. **Dependency Setup**:
   - Create `requirements.txt` with required framework and testing packages.
2. **Core Endpoint Code**:
   - Implement `app/api/health.py` with `HealthResponse` pydantic model and `GET /healthz` handler.
   - Wire `health.py` router into `app/main.py`.
3. **Automated Test Suite Creation**:
   - Implement comprehensive tests in `tests/test_health.py`.
4. **Execution & Validation**:
   - Run `pytest` to verify acceptance criteria 1-4 from [spec.md](file:///workspace/specs/spec.md).

### 5.2 Verification Checklist

- [ ] `GET /healthz` returns `200 OK`
- [ ] `GET /healthz` payload matches `{"status": "ok"}`
- [ ] Header `Content-Type` is strictly `application/json`
- [ ] `POST /healthz`, `PUT /healthz`, `DELETE /healthz` return `405 Method Not Allowed`
- [ ] Response time overhead is tested and verified under 100ms SLA
