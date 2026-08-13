# Functional Specification: GET /healthz Endpoint

## Goal
Provide a lightweight HTTP `GET /healthz` endpoint to allow infrastructure monitoring systems, orchestrators (e.g., Kubernetes), and load balancers to perform automated liveness checks and verify that the application service is active and responding to requests.

## Non-Goals
- Providing deep dependency health checks (e.g., checking database latency, cache server status, or downstream third-party APIs).
- Implementing authentication, authorization, or API key restrictions on the `/healthz` endpoint.
- Tracking application uptime history or serving performance metrics via this endpoint.
- Implementing write, mutation, or admin actions through `/healthz`.

## Acceptance Criteria
1. **Successful Response**: Sending an HTTP `GET` request to `/healthz` returns an HTTP `200 OK` status code when the application server is running.
2. **Response Content**: The response body returns a JSON payload containing `{"status": "ok"}` with the header `Content-Type: application/json`.
3. **HTTP Method Restrictions**: Requests using unsupported HTTP methods (e.g., `POST`, `PUT`, `DELETE`) to `/healthz` return an HTTP `405 Method Not Allowed` status code.
4. **Response Time**: The `/healthz` endpoint responds within 100 milliseconds under standard service load.
