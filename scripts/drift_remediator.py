import json
import hashlib
import logging
from pathlib import Path

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

BASE_DIR = Path(__file__).resolve().parent.parent
BASELINE_FILE = BASE_DIR / "config" / "security_baseline.json"
LIVE_CONFIG_FILE = BASE_DIR / "config" / "live_runtime_config.json"

def compute_hash(data: dict) -> str:
    return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()

def check_and_remediate():
    baseline = json.loads(BASELINE_FILE.read_text())
    live = json.loads(LIVE_CONFIG_FILE.read_text())

    if compute_hash(baseline) != compute_hash(live):
        logging.warning("DRIFT DETECTED: Live configuration deviates from PCI-DSS/RBI baseline!")
        for key, expected_val in baseline.items():
            if live.get(key) != expected_val:
                logging.error(f"Violation on '{key}': found '{live.get(key)}', expected '{expected_val}'")

        LIVE_CONFIG_FILE.write_text(json.dumps(baseline, indent=2))
        logging.info("REMEDIATION COMPLETE: Live configuration restored to compliant baseline.")
    else:
        logging.info("COMPLIANCE VERIFIED: Zero configuration drift detected.")

if __name__ == "__main__":
    check_and_remediate()