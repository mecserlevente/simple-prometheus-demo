# Prometheus + Grafana Demo: Quick Guide
## Prerequisites

- Docker + Docker Compose

## Quick Start

From the repo root:

```bash
docker compose up -d --build
```
Stop the docker:
```bash
docker compose down -v
```


## Check the components

- **App metrics:** <http://localhost:8000/metrics>  
  Look for `demo_counter_total` and `demo_counter_last_increment_timestamp`.

- **Prometheus UI:** <http://localhost:9090>  
  **Graph** → query `demo_counter_total`  
  **Rate example:** `rate(demo_counter_total[1m])` (≈ 0.2 increments/sec)

- **Grafana UI:** <http://localhost:3000>  
  **Login:** `admin / admin` (change in `docker-compose.yml` `env` if needed)  
  The dashboard **"Prometheus Demo Counter"** is auto-loaded and refreshes every 5s.

---

## What Each Component Does

### Python app (`app/app.py`)
- Starts a metrics HTTP server at `:8000/metrics` via `start_http_server(8000)`.
- Increments `demo_counter_total` every 5 seconds.
- Exposes metrics in Prometheus **text exposition format**.
- For more metrics types: https://prometheus.io/docs/concepts/metric_types/

### Prometheus (`prometheus/prometheus.yml`)
- Scrapes the app every 5s from `demo-app:8000` (Docker Compose service DNS).
- Stores time series in its local TSDB.

### Grafana (`grafana/provisioning/...`, `grafana/dashboards/demo.json`)
- Auto-configures a Prometheus data source pointing to `http://prometheus:9090`.
- Auto-loads the demo dashboard showing the counter and its per-second rate.

---

## Useful Prometheus Queries

**Raw counter**
```promql
demo_counter_total
```

**Per-second rate over 1 minute**
```promql
rate(demo_counter_total[1m])
```

**Total increase over the last 5 minutes**
```promql
increase(demo_counter_total[5m])
```
#### Change the Increment Period:

Edit `time.sleep(5)` in <i>app/app.py</i>, then rebuild:
```promql
docker compose up -d --build
```