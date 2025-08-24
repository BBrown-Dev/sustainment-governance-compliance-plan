# Script to simulate RPA bot metrics for Prometheus monitoring
# Exposes metrics on http://localhost:8000/metrics

import time, random, psutil
from prometheus_client import start_http_server, Counter, Gauge, Histogram

# Core metrics
RUNS = Counter("rpa_bot_runs_total", "Total bot runs", ["bot_id", "env", "status"])
ERRORS = Counter("rpa_bot_errors_total", "Total bot errors", ["bot_id", "env", "error_type"])
DURATION = Histogram(
    "rpa_bot_duration_seconds",
    "Bot run duration",
    ["bot_id", "env"],
    buckets=(0.5, 1, 2, 3, 5, 8, 13, 21, 34)  # Fibonacci-ish buckets for variety
)
QUEUE_LAT = Histogram(
    "rpa_bot_queue_latency_seconds",
    "Queue wait time before start",
    ["bot_id", "env"],
    buckets=(0.01, 0.05, 0.1, 0.2, 0.5, 1, 2)
)
CPU = Gauge("rpa_bot_cpu_pct", "Host CPU percent", ["host"])
MEM = Gauge("rpa_bot_mem_mb", "Host memory used (MB)", ["host"])
BACKLOG = Gauge("rpa_bot_backlog", "Items waiting to be processed", ["bot_id", "env"])

BOTS = [
    {"bot_id": "invoice_bot_us", "env": "prod"},
    {"bot_id": "csat_bot", "env": "prod"},
    {"bot_id": "po_bot_eu", "env": "staging"},
]

HOST = "runner-01"

backlog_values = {(bot["bot_id"], bot["env"]): 0 for bot in BOTS}

def tick():
    # host gauges
    CPU.labels(host=HOST).set(psutil.cpu_percent(interval=None))
    MEM.labels(host=HOST).set(psutil.virtual_memory().used / (1024*1024))

    bot = random.choice(BOTS)
    key = (bot["bot_id"], bot["env"])
    qlat = max(0.0, random.gauss(0.15, 0.07))
    QUEUE_LAT.labels(*key).observe(qlat)

    # simulate a run
    if random.random() < 0.15:
        error_type = random.choice(["HTTP_429","PARSER_101","AUTH_401","DB_TIMEOUT"])
        ERRORS.labels(*key, error_type).inc()
        RUNS.labels(*key, "failed").inc()
        DURATION.labels(*key).observe(random.uniform(0.5, 5.0))
        backlog_values[key] = random.randint(50, 300)
        BACKLOG.labels(*key).set(backlog_values[key])
    else:
        RUNS.labels(*key, "success").inc()
        DURATION.labels(*key).observe(max(0.2, random.gauss(3.0, 1.0)))
        backlog_values[key] = max(0, backlog_values[key] - random.randint(5, 20))
        BACKLOG.labels(*key).set(backlog_values[key])

if __name__ == "__main__":
    start_http_server(8000)
    print("Prometheus metrics exposing on http://localhost:8000/metrics")
    try:
        while True:
            tick()
            time.sleep(0.8)
    except KeyboardInterrupt:
        pass