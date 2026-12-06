---
name: usemo-outreach-campaigns
description: Build personalized bulk B2B sales prospecting videos from one presenter master video via UseMo usemo_quote_outreach, usemo_create_outreach_campaign, CLI (usemo outreach quote/create), or REST POST /api/v1/outreach/campaigns. Use for Loom-style website bubble campaigns (5 credits per visual variant or 25 credits with spoken prospect greeting splice); do not use for automated email sending, live sales calls, or unconsented third-party likenesses.
---

# UseMo Bulk Sales Outreach Video Campaigns

Generate personalized prospecting MP4 videos in bulk from one presenter master video (`base_video_asset_id`) or rep twin/clone (`twin_id` / `clone_ids` + `core_script`) plus a prospect list (website URLs or `{ name, company, website_url }`).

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
   - Either reuse an existing ready workspace presenter video (`base_video_asset_id` via `usemo_list_assets` / `GET /api/v1/assets`, `0` base video credits) or supply `twin_id` / `clone_ids` + `core_script` (`150` credits once for a gated presenter master video).
   - Confirm explicit presenter authorization (`consent_confirmed: true` for real-person media, or a registered digital twin with verified `TwinConsent`).
3. **Quote the entire batch before spending (0 credits):**
   Call `usemo_quote_outreach` (CLI: `usemo outreach quote`, REST: `POST /api/v1/outreach/campaigns/quote`) with:
   - `base_video_asset_id` (or `twin_id` / `clone_ids` + `core_script`)
   - `layout_mode`: `"loom_website_bubble"`, `"loom_cutaway_hybrid"`, or `"fullscreen_webcam"`
   - `personalization_mode`: `"logo_and_visual_pill"` (`5` cr/prospect) or `"spoken_name_splice"` (`25` cr/prospect)
   - `prospects`: array of 1 to 100 public website URLs or `{ name, company, website_url }` objects
4. **Create the campaign with an idempotency key:**
   Call `usemo_create_outreach_campaign` (CLI: `usemo outreach create --idempotency-key <uuidv4>`, REST: `POST /api/v1/outreach/campaigns` with header `X-Idempotency-Key: <uuidv4>`, honored for 24 hours) using the exact same payload fields verified in step 3.
5. **Poll the batch asynchronously to completion:**
   Poll `GET /api/v1/batches/{batch_id}` (or individual `job_id`s via `usemo_get_job` / `GET /api/v1/jobs/{job_id}`) until every prospect item reaches `completed` or `failed`. Persist every returned `asset_id` and refresh expiring signed download URLs via `GET /api/v1/assets/{asset_id}` (never send `X-API-Key` to CDN download hosts).

## 2. Published Credit Pricing

- **Visual personalization variant (`personalization_mode: "logo_and_visual_pill"` + `layout_mode: "loom_website_bubble"`):** `5` credits per prospect (~`$0.13` at Pro `$0.025`/cr down to ~`$0.08` at Agency Pro annual `$0.017`/cr).
- **Spoken greeting splice variant (`personalization_mode: "spoken_name_splice"`):** `25` credits per prospect (~`$0.63` at Pro down to ~`$0.43` at Agency Pro annual).
- **Failed-render guarantee:** Any base presenter or prospect render that fails technical or visual quality checks is automatically refunded at `$0`.

## 3. Security & Consent Rules

- Never ask for or log `usm_...` API keys in chat. If a key is pasted in conversation, refuse to store it and instruct the user to revoke and rotate it at `https://app.usemo.com/settings`.
- Never fabricate `consent_confirmed: true`; confirm explicit adult presenter authorization before rendering.
- Never retry an HTTP `422` refusal unchanged; inspect the returned field/policy reason and revise inputs.

## 4. When NOT to use UseMo

- **Automated email sending, inbox warmup, or CRM sequencing:** UseMo outputs rendered MP4 files and share links; send them through your sequencer or CRM.
- **Live sales calls, realtime video avatars, or WebRTC receptionists:** UseMo renders asynchronous MP4 files only.
- **Auth-walled prospect pages requiring login credentials:** Provide a public URL or approved screenshot asset instead.
- **Unconsented likenesses, public figures without documented permission, minors under 18, or NSFW media:** Hard HTTP `422` refusal before spend.
