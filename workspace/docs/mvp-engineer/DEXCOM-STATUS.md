# Dexcom API Status

**Last updated:** 2026-03-19

## Current Status

| Access Type | Status |
|-------------|--------|
| Sandbox Data | ✅ Active |
| Production Data | ⏳ Sandbox only — upgrade needed later |

## App Credentials (Sandbox)

- **App Name:** diabetic-ai
- **Client ID:** [see `.env.example` template]
- **Client Secret:** [see `.env.example` template]
- **Redirect URI:** `http://localhost:3000/auth/dexcom/callback`
- **Auth flow:** OAuth 2.0

## What You Can Do Now

Everything. Sandbox gives full API access with simulated CGM data. Build and test the complete integration against sandbox. The API shape is identical to production.

## Production Upgrade — When to Apply

**Do NOT apply yet.** Dexcom requires you to have tested the app with sandbox data first.

Apply when:
- CGM integration is working end-to-end against sandbox
- OAuth flow tested (auth → token → data pull)
- Estimated: Week 3-4

**How to apply:** developer.dexcom.com → My Apps → diabetic-ai → "Apply for upgrade"

**Purpose to select when applying:** Commercial (this is a freemium app, be honest)

**Lead time after applying:** 1–4 weeks

## Integration Notes

- API type: Retrospective (not real-time streaming — polling based)
- Polling interval: 5 min recommended
- Rate limits: check Dexcom docs at developer.dexcom.com/docs
- Sandbox base URL: `https://sandbox-api.dexcom.com`
- Production base URL: `https://api.dexcom.com`

**SECURITY:** Store Client ID and Secret only in `.env` file (never in docs or code).
