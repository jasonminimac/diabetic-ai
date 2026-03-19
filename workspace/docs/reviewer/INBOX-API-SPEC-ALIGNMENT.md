Task ID: TASK-API-SPEC-ALIGNMENT-001
Agent: MVP Engineer + ML Engineer (joint task)
Date: 2026-03-18
Description: Finalise the API contract between the backend and ML pipeline. Co-produced by MVP Engineer and ML Engineer to define the authoritative interface for parallel Phase 1 implementation.

Files produced:
- workspace/docs/SHARED-API-CONTRACT.md (primary deliverable)
- workspace/docs/ml-engineer/algorithms/SPIKE_DETECTION.md (updated — confidence score pseudocode added)

Summary:
- Wrote a comprehensive API contract covering: glucose ingest, spike detection, insulin ingest, meal ingest, activity ingest, daily insights, food correlations, and user profile endpoints.
- Defined request/response JSON schemas with field constraints for all endpoints.
- Architecture decision: ML service runs as a separate internal microservice, not co-located with backend. Service-to-service JWT auth.
- Confidence score output: 0.0–1.0 (float). 3 weighted components: rise magnitude (40%), sustained elevation (30%), peak clarity (30%).
- Spike types enumerated: post_meal, stress_likely, dawn_effect, exercise_rebound, unknown.
- Error handling strategy defined: fallback to cached results when ML is down; retry with exponential backoff; no data loss.
- Versioning strategy: semantic versioning, 4-week deprecation window, MAJOR for breaking changes.
- Rate/throughput: real-time for ingest (<500ms), <5 min spike detection latency, batch daily insights.
- SPIKE_DETECTION.md updated with full confidence score pseudocode, examples table, and low/high confidence scenario descriptions.
- Both engineers co-signed the contract.

Uncertainties:
- P2: Exact PostgreSQL schema for cgm_readings/spike_events not finalized — needs MVP Engineer to confirm column names match contract field names before implementation.
- P2: `estimatedGlycemicImpact` in meal ingest response — implementation requires population-average lookup table; not yet built. Marked as "insufficient history" fallback for MVP.
- P2: Push notification mechanism for spike alerts is referenced but not fully specced — UX Lead and MVP Engineer should align on this separately.
- P1: `spikeType` classification logic (post_meal vs stress_likely etc.) is mentioned in contract but algorithm for assigning it is not yet implemented in SPIKE_DETECTION.md — ML Engineer should add this in Week 2.
