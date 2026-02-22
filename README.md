# Provider Directory Data Integrity & Remediation Framework (CMS NPPES)

**One-line value:** Rule-based integrity scoring system that detects and prioritizes provider directory data quality issues at national scale.  
**Domain:** Health Informatics / Data Quality / Provider Operations  
**Status:** Operational Analytics Prototype ✅

---

## Why this exists (Impact)

Inaccurate provider directory data affects:
- Patient access
- Referral workflows
- Network adequacy compliance

This project builds a scalable framework to detect and prioritize directory issues using explainable healthcare rules.

---

## What it does

- ✅ Runs data quality rules across ~9.3M provider records
- ✅ Identifies missing contact info, invalid ZIP/state formats, taxonomy gaps
- ✅ Generates integrity scores (GREEN / YELLOW / RED)
- ✅ Creates ops-ready remediation worklists

---

## Architecture (High Level)

CMS NPPES Data → Rule Engine → Integrity Scoring  
→ Severity Classification → Remediation Worklists

---

## Tech Stack

- SQL (DuckDB)
- Python orchestration
- CSV operational outputs

---

## Analytics Logic

- Rule-based validation
- Provider-level aggregation
- Severity classification (HIGH / MED)
- Geo-aware filtering to reduce false positives

---

## Outputs

- Provider Integrity Scorecard
- Remediation Worklists
- Data Quality Rule Catalog
- Audit-ready run metadata

---

## Healthcare Impact

- Prioritizes high-risk directory records
- Supports compliance and credentialing teams
- Improves trust in provider data ecosystems

---

## Author Perspective

Designed to simulate real healthcare directory operations where explainability, governance, and operational usability matter more than complex modeling.
