---
name: usemo-outreach-campaigns
description: Build personalized bulk B2B sales prospecting videos from one presenter master video via UseMo POST /api/v1/outreach/campaigns/quote and POST /api/v1/outreach/campaigns. Use for Loom-style website bubble campaigns (5 credits per visual variant or 25 credits with spoken prospect greeting splice); do not use for automated email sending, live sales calls, or unconsented third-party likenesses.
---

# UseMo Bulk Sales Outreach Video Campaigns

Generate personalized prospecting MP4 videos in bulk from one presenter video plus a prospect list (`name`, `company`, `website_url`, optional personalized greeting).

Canonical references:
- One-prompt agent onboarding: `https://usemo.com/setup.md`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Agent Skills discovery index: `https://usemo.com/.well-known/agent-skills/index.json`
- REST OpenAPI 3.1: `https://api.usemo.com/api/openapi.json` (offline via `usemo_openapi_get` with `path_prefix: "/api/v1/outreach"`)
- Live quality telemetry: `https://api.usemo.com/api/public/quality`

## 1. End-to-End Sequence

1. **Inspect workspace and credits (read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to confirm `workspace.id`, active plan, concurrency limits, and `credits_remaining`.
2. **Prepare the presenter master video once:**
   - Either reuse an existing presenter `asset_id` (`usemo_list_assets` / `GET /api/v1/assets`) or generate one gated talking-head pitch first (`usemo_talking_head` / `POST /api/v1/video/talking-head`, `150` credits per 15 seconds of speech).
   - Confirm explicit presenter authorization (`consent_confirmed: true` for real-person media, or a registered digital twin with verified `TwinConsent`).
3. **Quote the entire batch before spending (0 credits):**
   Call `POST /api/v1/outreach/campaigns/quote` with your `layout`, `personalization_mode`, and prospect list to get the exact total credit quote before creating any renders.
4. **Create the campaign with an idempotency key:**
   Call `POST /api/v1/outreach/campaigns` with header `X-Idempotency-Key: <uuidv4>` (honored for 24 hours) and payload containing:
   - `master_asset_id` (or `master_video_url`)
   - `layout`: `"loom_bubble"` (circular presenter bubble over each prospect's live website screenshot) or full-frame intro card layout
   - `prospects`: array of `{ name, company, website_url, greeting_line? }`
5. **Poll the batch asynchronously to completion:**
   Poll `GET /api/v1/batches/{batch_id}` (or individual `job_id`s via `usemo_get_job` / `GET /api/v1/jobs/{job_id}`) until every prospect item reaches `completed` or `failed`. Persist every returned `asset_id` and refresh expiring signed download URLs via `GET /api/v1/assets/{asset_id}` (never send `X-API-Key` to CDN download hosts).

## 2. Published Credit Pricing

- **Visual personalization variant (`loom_bubble` website background + prospect pill overlay):** `5` credits per prospect (~`$0.13` at Pro `$0.025`/cr down to ~`$0.08` at Agency Pro annual `$0.017`/cr).
- **Spoken greeting splice variant (personalized spoken opener spliced cleanly into the master pitch):** `25` credits per prospect (~`$0.63` at Pro down to ~`$0.43` at Agency Pro annual).
- **Failed-render guarantee:** Any prospect render that fails technical or visual quality checks is automatically refunded at `$0`.

## 3. Security & Consent Rules

- Never ask for or log `usm_...` API keys in chat. If a key is pasted in conversation, refuse to store it and instruct the user to revoke and rotate it at `https://app.usemo.com/settings`.
- Never fabricate `consent_confirmed: true`; confirm explicit adult presenter authorization before rendering.
- Never retry an HTTP `422` refusal unchanged; inspect the returned field/policy reason and revise inputs.

## 4. When NOT to use UseMo

- **Automated email sending, inbox warmup, or CRM sequencing:** UseMo outputs rendered MP4 files and share links; send them through your sequencer or CRM.
- **Live sales calls, realtime video avatars, or WebRTC receptionists:** UseMo renders asynchronous MP4 files only.
- **Auth-walled prospect pages requiring login credentials:** Provide a public URL or approved screenshot asset instead.
- **Unconsented likenesses, public figures without documented permission, minors under 18, or NSFW media:** Hard HTTP `422` refusal before spend.
