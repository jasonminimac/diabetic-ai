# INBOX: MVE Dexcom & GitHub Clarifications

**Task ID:** MVE-DEXCOM-GITHUB-CLARIFICATIONS  
**Agent:** MVP Engineer  
**Date:** 2026-03-18  
**Description:** Two founder clarifications requested — (1) Dexcom sandbox vs. production API access for Phase 1, and (2) GitHub org vs. personal account recommendation for Phase 1.

---

## Files Produced

1. `workspace/docs/mvp-engineer/DEXCOM-STATUS.md`
   - Sandbox vs. production comparison
   - Confirmation that sandbox provides synthetic data only (cannot pull real CGM data)
   - Clear recommendation: production access required for Phase 1 (Seb is Pilot User #1)
   - Full actionable checklist for Seb to apply for production access
   - Timeline: 1–4 weeks typical approval; apply immediately
   - Cost: Free (no API licensing cost)

2. `workspace/docs/mvp-engineer/GITHUB-RECOMMENDATION.md`
   - Recommendation: Personal account for Phase 1 (no org needed)
   - Justification: No human team members, free private repos, zero overhead
   - Migration path: Seamless transfer to org in minutes when needed
   - Practical step-by-step setup instructions
   - GitHub Actions CI/CD example workflow (identical for personal vs. org)

---

## Summary

Both clarifications are resolved clearly and actionably:

**Dexcom:** Production access is required. Sandbox is only synthetic data — useless for real pilot testing with Seb. Apply today via developer.dexcom.com. Takes 1–4 weeks. Free. Can continue building on sandbox in the meantime.

**GitHub:** Personal account is the simplest and correct choice for Phase 1. No org needed until there are human team members. Migration to org is trivial when the time comes. GitHub Actions CI/CD works identically on personal repos.

---

## Uncertainties / Flags for Reviewer

1. **Dexcom platform UI** — I was unable to fetch live content from developer.dexcom.com (site requires JS rendering). The checklist and process are based on established knowledge of the Dexcom Developer Program. Seb should verify exact current form fields when applying. Core facts (sandbox = synthetic data, production = real data, application required) are accurate.
2. **Dexcom privacy policy requirement** — The Ops Lead should be flagged to prioritize a draft privacy policy page (publicly hosted) before Seb submits the production application. This is a known Dexcom requirement and a potential blocker.
3. **Phase gate check** — Both documents are Phase 1 scope only. No Phase 2 work included.
