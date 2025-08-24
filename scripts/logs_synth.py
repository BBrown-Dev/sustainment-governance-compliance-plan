# Script to generate synthetic logs for RPA bot operations
# Logs include normal operations, retries, errors, and resource usage
# Outputs logs as JSON lines to stdout
import json, random, time, uuid, psutil
from datetime import datetime, timezone

BOTS = [
    {"bot_id": "invoice_bot_us", "env": "prod", "version": "2.3.1"},
    {"bot_id": "csat_bot", "env": "prod", "version": "1.9.0"},
    {"bot_id": "po_bot_eu", "env": "staging", "version": "3.0.0-rc1"},
]

def now():
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")

def emit(event: dict):
    print(json.dumps(event), flush=True)

def run_once(bot_to_run):
    corr = str(uuid.uuid4())
    emit({
        "timestamp": now(), "env": bot_to_run["env"], "bot_id": bot_to_run["bot_id"], "version": bot_to_run["version"],
        "severity":"INFO","event":"run_started","correlation_id":corr,
        "queue_latency_ms": random.randint(50, 600), "input_items": random.randint(20, 300)
    })

    # Simulate steps
    time.sleep(0.1)
    emit({
        "timestamp": now(), "env": bot_to_run["env"], "bot_id": bot_to_run["bot_id"], "version": bot_to_run["version"],
        "severity":"INFO","event":"step_completed","step":"login","duration_ms": random.randint(200, 900),
        "correlation_id": corr
    })

    # Chance of transient error
    if random.random() < 0.2:
        emit({
            "timestamp": now(), "env": bot_to_run["env"], "bot_id": bot_to_run["bot_id"], "version": bot_to_run["version"],
            "severity":"WARN","event":"retry_scheduled","reason":"HTTP_429",
            "retry_count":1,"backoff_ms": random.randint(500, 1500),"correlation_id": corr
        })
        time.sleep(0.05)

        # 70% chance recovery
        if random.random() < 0.7:
            emit({
                "timestamp": now(), "env": bot_to_run["env"], "bot_id": bot_to_run["bot_id"], "version": bot_to_run["version"],
                "severity":"INFO","event":"retry_success","retry_count":1,
                "duration_ms": random.randint(400, 1000),"correlation_id": corr
            })
        else:
            emit({
                "timestamp": now(), "env": bot_to_run["env"], "bot_id": bot_to_run["bot_id"], "version": bot_to_run["version"],
                "severity":"ERROR","event":"step_failed","step":"fetch_api","error_code":"HTTP_429_PERSISTENT",
                "message":"Rate limit sustained beyond retries","correlation_id": corr
            })
            emit({
                "timestamp": now(), "env": bot_to_run["env"], "bot_id": bot_to_run["bot_id"], "version": bot_to_run["version"],
                "severity":"ERROR","event":"dead_lettered","queue": f"{bot_to_run['bot_id']}_dlq",
                "reason":"non_recoverable_after_retries","correlation_id": corr
            })
            return

    # Completed
    time.sleep(0.1)
    cpu = psutil.cpu_percent(interval=None)
    mem = psutil.virtual_memory().used / (1024*1024)
    emit({
        "timestamp": now(), "env": bot_to_run["env"], "bot_id": bot_to_run["bot_id"], "version": bot_to_run["version"],
        "severity":"INFO","event":"run_completed","status":"success","items_processed": random.randint(10, 300),
        "duration_ms": random.randint(1500, 8000),"cpu_pct": round(cpu,1),"mem_mb": round(mem,1),
        "correlation_id": corr
    })

if __name__ == "__main__":
    try:
        while True:
            bot = random.choice(BOTS)
            run_once(bot)
            time.sleep(random.uniform(0.2, 0.8))
    except KeyboardInterrupt:
        pass