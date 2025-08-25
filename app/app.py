import time
import signal
import sys
from prometheus_client import Counter, Gauge, start_http_server

# A monotonically increasing counter (Prometheus standard naming: *_total)
demo_counter = Counter("demo_counter_total", "Demo counter that increments every 5 seconds")

# Optional: track last increment time as a gauge for quick sanity checks
last_increment_ts = Gauge("demo_counter_last_increment_timestamp", "Unix timestamp of last increment")

def run():
    start_http_server(8500)  # Expose /metrics on :8500
    print("Metrics server listening on :8500/metrics")

    # graceful exit
    def handle_sig(sig, frame):
        print("Shutting down...")
        sys.exit(0)

    for s in (signal.SIGINT, signal.SIGTERM):
        signal.signal(s, handle_sig)

    while True:
        demo_counter.inc()
        last_increment_ts.set_to_current_time()
        print("Incremented demo_counter_total")
        time.sleep(5)

if __name__ == "__main__":
    run()
