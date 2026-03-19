Task ID: TASK-OPS-INFRA-001
Agent: Ops Lead
Date: 2026-03-18
Description: Phase 1 Infrastructure Proposal — near-zero-cost alternative to AWS Fargate for single pilot user (Seb). Founder constraint: <£20/month, PostgreSQL required, must be able to migrate to AWS.

Files produced:
- workspace/docs/PHASE1-INFRA-PROPOSAL.md

Summary:
Proposed Railway as the Phase 1 infrastructure platform over AWS Fargate. Key findings:
- Railway supports PostgreSQL natively, runs Docker containers (same Dockerfile as DEPLOYMENT.md), costs ~£8–12/month for 1 user
- AWS Fargate setup documented by MVP Engineer costs £30–45/month with significant Terraform/VPC overhead — overkill for a 1-user pilot
- Migration path to AWS is straightforward: pg_dump + same Docker image → AWS RDS + ECS/Fargate, estimated 15–30 min downtime for Phase 1
- TimescaleDB: Standard PostgreSQL with proper indexing recommended for Phase 1; TimescaleDB upgrade in Phase 2
- CI/CD: GitHub auto-deploy (10 lines YAML) vs. full ECR/ECS pipeline

Six sections delivered as required:
1. Recommended Solution (Railway, cost breakdown: £8–12/month)
2. Architecture Diagram (Mobile → Railway API → PostgreSQL → Cloudflare R2 backup)
3. Migration Path (pg_dump procedure, zero-downtime option for Phase 2, cost comparison table)
4. Deployment Instructions (step-by-step: account, DB, Docker, env vars, CI/CD, monitoring)
5. Risks & Tradeoffs (cold starts: none on Hobby plan; SLA: ~99.5% no formal guarantee; lock-in: LOW — Docker + standard Postgres)
6. Comparison Table (Railway vs. Render vs. Fly.io vs. Supabase vs. AWS)

Uncertainties:
1. TimescaleDB on Railway: Standard plugin doesn't include it. Document recommends standard PostgreSQL with BRIN indexing for Phase 1. If ML Engineer requires TimescaleDB immediately, may need Docker custom service (+£2–3/month, still under £20 cap).
2. 50GB storage for 1 user: Technically specified in task brief but realistically Phase 1 is <100MB. Document addresses this but notes that 50GB would require Railway Pro DB add-on (~£10/month for storage alone — still under £20 cap total).
3. Fly.io multi-region: If founder wants EU + US data residency from day 1 (for regulatory compliance), Fly.io is a better choice than Railway. Document notes this trade-off but defers the decision to founder.
4. Render vs Railway: Both are viable. Railway was chosen for simplicity but reviewer may prefer Render if there are reliability concerns with Railway.
