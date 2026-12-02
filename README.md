# FinTech DevSecOps & Compliance-as-Code Platform

A banking-grade DevSecOps reference architecture implementing automated Policy-as-Code guardrails (PCI-DSS & RBI data localization), full-stack API observability, and self-healing configuration drift remediation.

## Architecture & Capabilities
1. **Policy-as-Code CI Gate (`.github/workflows/devsecops-gate.yml`):**
   - Scans Terraform infrastructure on every push and Pull Request using **Checkov** and **Trivy**.
   - Enforces AWS KMS customer-managed encryption, S3 versioning, strict public access blocks, and a custom policy (`CKV2_CUSTOM_RBI_001`) requiring `ap-south-1` (Mumbai) data localization.
2. **Full-Stack Observability (`observability/`):**
   - Containerized Python/Flask regulatory reporting microservice running as a non-root user.
   - **Prometheus** scraping custom request counters and latency histograms with SLA alerting rules (`HighRegulatoryAPIErrorRate`, `HighRegulatoryAPILatency`), visualized in **Grafana** alongside **Loki** log aggregation.
3. **Configuration Drift Auto-Remediation (`scripts/drift_remediator.py`):**
   - SHA-256 baseline integrity verification against `config/security_baseline.json` that detects unauthorized changes (e.g., TLS downgrades or exposed endpoints) and restores compliance automatically.

## Quick Start
```bash
# 1. Start the local observability stack
cd observability && docker compose up -d --build

# 2. Run configuration drift detection & auto-remediation
python scripts/drift_remediator.py 
```