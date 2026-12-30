# Observability Lab

A small hands-on lab for investigating application performance with OpenTelemetry and Grafana.

## Stack

- Python (Flask) application
- PostgreSQL
- OpenTelemetry auto-instrumentation
- Grafana with Tempo, Loki and Prometheus (`grafana/otel-lgtm`)
- Docker Compose

## How to run

1. Start Docker Desktop.
2. Run `docker compose up --build`.
3. Open the app at http://localhost:8000 and Grafana at http://localhost:3000.

| Endpoint  | Purpose                  |
|-----------|--------------------------|
| `/`       | Normal request           |
| `/produk` | Simple database query    |
| `/lambat` | Slow request exercise    |
| `/error`  | Intentional error        |

## Case study: slow endpoint

**Symptom:** `GET /lambat` took about 2 seconds.

**Investigation:** I analyzed the request traces in Grafana Tempo.

**Root cause:** A database query with an artificial delay (`pg_sleep(2)`), added on purpose for this exercise.

**Fix:** I replaced it with `SELECT 1`.

**Result:** The traced request dropped from about 2 s to 9.36 ms.

### Before

![Trace before the fix](screenshots/before.png)

### After

![Trace after the fix](screenshots/after.png)

## Next steps

- Reproduce a slow query on a large table and fix it with an index.
- Add database connection pooling and compare the results.
