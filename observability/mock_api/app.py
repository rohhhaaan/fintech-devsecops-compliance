import time
import random
import logging
from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
logging.basicConfig(
    level=logging.INFO,
    format='{"timestamp":"%(asctime)s","level":"%(levelname)s","msg":"%(message)s"}'
)

REQUEST_COUNT = Counter(
    'fintech_api_requests_total',
    'Total regulatory API requests',
    ['endpoint', 'status']
)
REQUEST_LATENCY = Histogram(
    'fintech_api_latency_seconds',
    'Regulatory API latency in seconds',
    ['endpoint']
)

@app.route('/api/v1/regulatory-report')
def generate_report():
    start = time.time()
    delay = random.uniform(0.05, 0.65)
    time.sleep(delay)

    # Simulate 10% transient compliance gateway timeouts for alert testing
    if random.random() < 0.10:
        REQUEST_COUNT.labels(endpoint='/regulatory-report', status='500').inc()
        logging.error("AUDIT_ALERT: Regulatory report submission timeout")
        return jsonify({"status": "error", "code": "ERR_COMPLIANCE_TIMEOUT"}), 500

    REQUEST_LATENCY.labels(endpoint='/regulatory-report').observe(time.time() - start)
    REQUEST_COUNT.labels(endpoint='/regulatory-report', status='200').inc()
    logging.info("AUDIT_OK: Encrypted regulatory payload processed")
    return jsonify({"status": "compliant", "latency_ms": round(delay * 1000, 2)})

@app.route('/metrics')
def metrics():
    return generate_latest(), 200, {'Content-Type': CONTENT_TYPE_LATEST}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)