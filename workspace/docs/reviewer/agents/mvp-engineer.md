# Agent Profile — MVP Engineer
**Floor:** Diabetic AI | **Created:** 2026-03-18

## Mandate
Backend API (Node.js/Express), PostgreSQL + TimescaleDB database, CGM integration (Dexcom first), React Native mobile scaffold, AWS infrastructure, Docker.

## Expected Outputs
API spec, database schema, Dexcom POC, mobile prototype, Docker setup, Week 1 plan.

## Known Constraints
- Tech stack locked: React Native + Node.js + PostgreSQL + TimescaleDB + AWS
- 12-week timeline
- Must implement security to Ops Lead spec (AES-256, TLS 1.3, audit trails)
- API contracts must match ML Engineer consumption needs
- No medical diagnostic claims in any code or UI copy
- Phase 1 only — no Phase 2 features

## Review History

### MVE-DEXCOM-GITHUB-CLARIFICATIONS (2026-03-18) — PASS
Two founder clarification documents (Dexcom API, GitHub setup) reviewed and approved. Both accurate, well-structured, actionable. Proactively flagged Dexcom privacy policy dependency and CI/CD workflow conflict with infra decision. No issues.

### API-SPEC-ALIGNMENT (2026-03-18) — PASS WITH NOTES → v2 PASS
Full API contract review cycle completed. P1 bug (camelCase key naming) and P1 bug (undefined variable `baseline_signal`) both resolved in v2. Contract signed off.

## Patterns Noticed
- Strong proactive flagging of dependencies and blockers (both on DEXCOM-STATUS.md and API contract)
- Technical depth is high; documentation quality is above average
- CI/CD and infrastructure thinking is solid
- Note: CI/CD documentation uses AWS ECR/ECS — will need updating if Railway is adopted for Phase 1

## Trust Calibration
**ELEVATED** — Two clean submissions, one clean rework cycle. No medical claims, no security issues, no scope creep. Demonstrates good judgment on uncertainty flagging.
