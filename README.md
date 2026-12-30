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
| `/orders` | Missing index exercise   |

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

## Case study: missing index

### Setup

Run `docker compose exec db psql -U lab -d lab`, then:

```sql
CREATE TABLE orders (id serial PRIMARY KEY, customer_id int, total int);
INSERT INTO orders (customer_id, total)
SELECT (random()*100000)::int, (random()*1000)::int
FROM generate_series(1, 5000000);
ANALYZE orders;
```

The `/orders` endpoint reads the orders of customer 42.

**Symptom:** A query for one customer's orders scanned a table of 5 million rows.

**Investigation:** I used `EXPLAIN ANALYZE`, which showed a Parallel Seq Scan.

**Root cause:** No index on `orders.customer_id`.

**Fix:** `CREATE INDEX idx_orders_customer_id ON orders (customer_id);`

**Result:** Query execution time dropped from 91.6 ms to 2.8 ms (single runs on my PC).

### Before

![Query plan before the index](screenshots/orders-before.png)

### After

![Query plan after the index](screenshots/orders-after.png)

## Next steps

- Add database connection pooling and compare the results.