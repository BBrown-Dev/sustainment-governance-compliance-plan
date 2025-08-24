# Sustainment Model – TechFlow Solutions Automation Platform

## 1. Purpose
To ensure all deployed automations remain **healthy, observable, performant, and scalable** as the platform grows across business units.

---

## 2. Monitoring Strategy
- **Centralized Logging**:  
  - JSON log format with fields: `timestamp`, `bot_id`, `severity`, `event`, `correlation_id`.
  - Log aggregation via ELK stack or Azure Monitor.
- **Metrics Collection**:  
  - `psutil` for CPU/memory usage.
  - `prometheus_client` for custom metrics (transactions processed, error counts).
- **Synthetic Transactions**:  
  - Scheduled “canary” runs to validate bot health.
- **Alerting**:  
  - Threshold‑based alerts (i.e. >5% error rate in 10 min).
  - PagerDuty or MS Teams integration.

---

## 3. Failure Handling
- **Exception Taxonomy**:  
  - Recoverable (network timeout, API rate limit).  
  - Non‑recoverable (schema change, credential failure).
- **Automated Recovery**:  
  - Retry with exponential backoff.
  - Dead‑letter queue for unresolved cases.
- **Incident Workflow**:  
  - Auto‑create GitHub issue with log snippet and correlation ID.

---

## 4. Performance Optimization
- **Profiling**: `cProfile` for Python code hotspots.
- **Resource Scaling**:  
  - Containerized bots with horizontal scaling.
  - Serverless triggers for burst workloads.
- **Code Hygiene**:  
  - Modular design, shared libraries, linting in CI.

---

## 5. Scaling Infrastructure
- **From Single‑User to Multi‑User**:  
  - Orchestrator (i.e. Control Room or Airflow) for scheduling.
  - Role‑based access control.
- **CI/CD**:  
  - GitHub Actions for build/test/deploy.
  - Automated version tagging and changelogs.

---

## 6. Sustainment Flow Diagram
See `/diagrams/sustainment_flow.png`.

---

## 7. References
- ScottMadden. (2018). *Plan a sustainable, enterprise‑wide RPA model* [White paper](https://www.scottmadden.com/content/uploads/2018/03/ScottMadden_Plan-a-Sustainable-Enterprise-wide-RPA-Model.pdf).
- RPATech. (2024). *Building a sustainable automation strategy* [Blog](https://www.rpatech.ai/sustainable-automation-strategy/).