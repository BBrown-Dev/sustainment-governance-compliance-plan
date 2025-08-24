# Sustainment, Governance, and Compliance Plan – TechFlow Solutions

A long‑term **sustainment model**, **governance framework**, and **compliance strategy** for scaling Python‑based RPA automations across multiple business units while keeping them **safe, observable, and compliant**.

---

## 📂 Deliverables

### 1. Sustainment Model
- **Documentation:** [`/docs/sustainment_model.md`](docs/sustainment_model.md)  
  Describes monitoring, failure handling, performance optimization, and scaling strategies.
- **Diagram:** [`/diagrams/sustainment_flow.png`](diagrams/sustainment_flow.png)  
  Visual flow of bot execution → logging → monitoring → alerting → recovery.
- **Synthetic Data & Scripts:**  
  - [`/scripts/logs_synth.py`](scripts/logs_synth.py) – Generates realistic JSON logs.  
  - [`/scripts/metrics_synth.py`](scripts/metrics_synth.py) – Exposes Prometheus metrics for dashboards/alerts.  
  - [`/data/synthetic_logs.jsonl`](data/synthetic_logs.jsonl) – Sample log output.

---

### 2. Governance Framework
- **Documentation:** [`/docs/governance_model.md`](docs/governance_model.md)  
  Defines roles, repository standards, change management, and risk controls.
- **Diagram:** [`/diagrams/governance_structure.png`](diagrams/governance_structure.png)  
  Shows governance workflow from intake → development → review → approval → deployment → audit.

---

### 3. Compliance Strategy
- **Documentation:** [`/docs/compliance_strategy.md`](docs/compliance_strategy.md)  
  Maps regulatory concerns to mitigations, outlines auditability measures, and cites authoritative sources.

---

## 🚀 Quick Start

1. **Clone the repo:**
   ```bash
   git clone https://github.com/BBrown-Dev/sustainment-governance-compliance-plan.git
   cd sustainment-governance-compliance-plan
   ```

2. **Run synthetic log generator:**
   ```bash
   python scripts/logs_synth.py | tee data/synthetic_logs.jsonl
   ```

3. **Run Prometheus metrics exporter:**
   ```bash
   python scripts/metrics_synth.py
   # Visit http://localhost:8000/metrics
   ```

4. **Open diagrams** in `/diagrams` for visual workflows.

---

## 📜 References

- NHS Transformation Directorate. (n.d.). *Sustaining RPA*. https://transform.england.nhs.uk/key-tools-and-info/guidance-for-designing-delivering-and-sustaining-rpa-within-the-nhs/sustaining-rpa/
- Roboyo. (2022). *RPA Governance Guide*. https://roboyo.global/app/uploads/2022/05/Roboyo-RPA-Governance-Guide-white-paper.pdf
- Mindfire Solutions. (2024). *RPA in regulatory compliance: Ensuring auditability and traceability*. https://www.mindfiresolutions.com/blog/2024/11/rpa-in-regulatory-compliance/
- Optiblack. (2025). *10 RPA security best practices for compliance*. https://optiblack.com/insights/10-rpa-security-best-practices-for-compliance

---

## 📌 About
This repository was developed as part of the CST 690 – Robotic Process Automation course to demonstrate **engineering‑grade sustainment, governance, and compliance** for enterprise automation platforms.