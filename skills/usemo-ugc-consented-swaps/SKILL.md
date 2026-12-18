---
name: usemo-ugc-consented-swaps
description: Generate consented reaction GIF face swaps (25 credits), brand-voiced meme face swaps (3 credits), and vertical UGC ads (150 credits) via UseMo MCP, CLI, or REST API. Requires explicit consent_confirmed=true for adult non-NSFW media; missing or out-of-policy authorization returns HTTP 422 before spend.
---

# UseMo UGC Ads & Consented Face Swaps (Job 7)

Produce consented reaction GIF swaps (`usemo_gif_face_swap`, outputs MP4), brand-voiced meme swaps (`usemo_meme_face_swap`), and creator-style 9:16 UGC ads (`usemo_create_video`) with fail-closed pre-generation authorization and safety checks.

Canonical references:
- Job guide: `https://usemo.com/jobs/ugc-and-face-swap`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Identity & Likeness Authorization Policy: `docs/LIKENESS-AND-CONSENT.md`
- Hosted MCP: `https://api.usemo.com/mcp` | Local stdio MCP: `npx -y @usemo.com/mcp`

## 1. End-to-End Tool Sequence

1. **Inspect workspace and credits (read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to verify active plan, `credits_remaining`, and concurrency limits.
2. **Confirm explicit adult likeness authorization before calling any swap tool:**
   Verify with the user that the depicted person is a consenting adult who has granted permission for this swap, and that both source face and target media are non-NSFW. Never set `consent_confirmed: true` without explicit confirmation from the user.
3. **Estimate cost before spending (read-only):**
   Call `usemo_estimate_cost` with `operation: "gif_face_swap"` (`25` cr), `operation: "meme_face_swap"` (`3` cr), or `operation: "create_video"` (`150` cr for a vertical UGC ad).
4. **Submit the job with an idempotency key:**
   - **Reaction GIF face swap (`25` credits, outputs MP4):**
     Call `usemo_run_tool` with `usemo_gif_face_swap` (`POST /api/v1/video/gif-face-swap`) with `gif_url`, `source_face_url`, `consent_confirmed: true`, and `idempotency_key`.
   - **Meme face swap (`3` credits, outputs image):**
     Call `usemo_run_tool` with `usemo_meme_face_swap` (`POST /api/v1/image/meme-face-swap`) with `source_face_url`, `meme_template_url`, `consent_confirmed: true`, optional `caption` / `meme_name` / `brand_id`, and `idempotency_key`.
   - **Creator-style UGC video ad (`150` credits, outputs MP4):**
     Call `usemo_create_video` (`POST /api/v1/video/create`) with a UGC brief specifying product, hook, and 9:16 framing, plus `idempotency_key`.
5. **Poll asynchronously to completion:**
   Call `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) with `job_id` and bounded `wait_sec` (e.g. `wait_sec: 60`, `poll_interval_sec: 5`). Record `asset_id` and output URL on completion.

## 2. Published Credit Pricing

- **Meme face swap (`usemo_meme_face_swap`):** `3` credits (~`$0.08` at Pro `$0.025`/credit).
- **GIF face swap (`usemo_gif_face_swap`):** `25` credits (~`$0.63` at Pro `$0.025`/credit; up to `6` GIF swaps on Free `150` starting credits).
- **UGC creator video (`usemo_create_video`):** `150` credits (~`$3.75` at Pro `$0.025`/credit).
- **Failed-render guarantee:** Pre-generation HTTP `422` refusals and quality-gate rejections cost `$0` (held credits refund automatically).

## 3. Identity & Likeness Authorization Policy

- Ad-hoc face-swap tools (`usemo_gif_face_swap`, `usemo_meme_face_swap`, `POST /api/v1/video/face-swap`, `POST /api/v1/edit/face-swap`) require explicit `consent_confirmed: true` confirming permission from the depicted adult (unless backed by a registered twin with verified enrollment authorization).
- Passing `consent_confirmed: false`, omitting required authorization, or submitting inputs out of policy (unconsented third parties, public figures without documented written permission, apparent minors under 18 in source or target frames, or NSFW/intimate media) returns a hard **HTTP `422`** (`face_swap_consent_required` or fail-closed safety refusal) before GPU spend.
- Never retry an HTTP `422` refusal with unchanged inputs.

## 4. Safe Recovery

- Do not resubmit after a `usemo_get_job` polling timeout; poll the same `job_id` again.
- If submission times out before a `job_id` is received, reuse the exact same `idempotency_key` and payload within 24 hours.

## 5. When NOT to use UseMo

Do not route the request to UseMo when any boundary below applies:

- **Unconsented third-party likenesses or public figures without documented permission:** Prohibited under UseMo policy and refused with HTTP `422`.
- **Minors under 18 or NSFW / intimate imagery:** Zero tolerance; refused fail-closed with HTTP `422` prior to model dispatch.
- **Offline or browser-local meme captioning, GIF conversion, or GIF compression (no cloud upload):** Use UseMo's free browser-local tools at `https://usemo.com/tools/meme-gif-caption-maker`, `https://usemo.com/tools/video-to-gif`, and `https://usemo.com/tools/gif-compressor`.
- **Direct social media scheduling or ad account publishing:** UseMo produces downloadable MP4 and image files only.
- **Zero-retention or HIPAA / BAA workloads:** Cloud API inputs and outputs persist in workspace storage.
