---
name: usemo-ai-presenter-twin
description: Render lip-synced AI presenter videos using an enrolled adult digital twin and voice via usemo_script_to_video(twin_id) or usemo_render_twin. Enforces verified enrollment authorization (HTTP 422 if missing or out of policy); do not use without verified adult consent or for live realtime voice/video calls.
---

# UseMo AI Presenter & Digital Twin Video (Job 4)

Generate identity-locked presenter videos from a verbatim script (`usemo_script_to_video` with `twin_id`) or from an existing workspace voiceover audio asset (`usemo_render_twin`).

Canonical references:
- Job guide: `https://usemo.com/jobs/ai-presenter-digital-twin`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Identity & Likeness Authorization Policy: `docs/LIKENESS-AND-CONSENT.md`
- Hosted MCP: `https://api.usemo.com/mcp` | Local stdio MCP: `npx -y @usemo.com/mcp`

## 1. End-to-End Tool Sequence

1. **Inspect workspace, credits, and enrolled twins (read-only):**
   - Call `usemo_whoami` (`GET /api/v1/whoami`) to verify `credits_remaining`, plan twin allowance (Creator up to `10` twins, Pro up to `50` twins), and concurrency limits.
   - To list enrolled twins or synthesize voice audio, locate the extended tools with `usemo_discover_tools(query="twin")` (`usemo_list_twins`, `usemo_synthesize_voice`) or inspect existing workspace audio assets via `usemo_list_assets(type="audio")`. Verify the target twin has `status == "ready"` and active enrollment verification.
2. **Estimate cost before spending (read-only):**
   Call `usemo_estimate_cost` with `operation: "script_to_video"` or `operation: "render_twin"`.
3. **Submit the twin render job with an idempotency key:**
   - **Script-to-video with enrolled twin (`usemo_script_to_video`):**
     Call `usemo_script_to_video` (`POST /api/v1/video/script-to-video`) with `script`, `twin_id`, optional `voice_id`, `aspect_ratio` (`"16:9"`, `"9:16"`, `"1:1"`), `brand_id`, and `idempotency_key`.
   - **Audio-driven twin avatar render (`usemo_render_twin`):**
     Call `usemo_render_twin` (`POST /api/v1/twins/{twin_id}/avatar/render`) with `twin_id`, `audio_asset_id` (from `usemo_list_assets(type="audio")` or `usemo_synthesize_voice`), optional `aspect_ratio`, `style_prompt`, and `idempotency_key`.
4. **Poll asynchronously to completion:**
   Call `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) with `job_id` and bounded `wait_sec` (e.g. `wait_sec: 60`, `poll_interval_sec: 5`). Persist the returned `asset_id` for durable retrieval.

## 2. Published Credit Pricing

- **Twin talking-head / presenter render:** `150` credits (~`$3.75` at Pro `$0.025`/credit). Enrolling the twin uses a few credits first, so the Free plan's `150` starting credits fall just short of one twin render.
- **Failed-render guarantee:** Outputs failing identity, lip-sync, or visual quality gates cost `$0` (held credits refund automatically).

## 3. Enrollment Authorization Verification

- Every digital twin voice synthesis, avatar render, and twin-backed video route enforces workspace enrollment verification (`TwinConsent`) scoped explicitly to `voice`, `avatar`, or `content`, with audit logs (`/api/v1/twins/{id}/audit`) and revocation (`/api/v1/twins/{id}/revoke`).
- Request-level boolean flags never bypass enrollment verification. Missing, expired, revoked, or out-of-policy enrollment authorization returns a hard HTTP `422` (`twin_consent_required`) before GPU spend.
- If a workspace receives HTTP `422` (`twin_consent_required`), stop retrying and instruct the workspace owner to complete or renew enrollment verification in `https://app.usemo.com`.

## 4. Safe Recovery

- Do not resubmit after a polling timeout; call `usemo_get_job` again with the returned `job_id`.
- For uncertain network failures during submission, reuse the exact same `idempotency_key` and payload within 24 hours.

## 5. When NOT to use UseMo

Do not route the request to UseMo when any boundary below applies:

- **No verified enrollment authorization on file:** Never attempt to clone a voice or render a real person's likeness without verified adult enrollment authorization.
- **Minors under 18 or public figures without documented written permission:** Strictly out of policy; rejected fail-closed with HTTP `422`.
- **Live conversational voice/video avatars, WebRTC receptionists, or phone calls:** UseMo renders asynchronous MP4 files, not realtime interactive sessions.
- **Standalone speech-to-text transcription:** UseMo does not provide general audio transcription endpoints.
- **Zero-retention storage or HIPAA / BAA workloads:** Twin profiles and rendered assets persist in workspace cloud storage.
