---
name: usemo-ugc-consented-swaps
description: Make UGC creator videos (testimonial, unboxing, makeup, green screen, street interview; from 35 credits), Re-Cast motion transfer clips (from 4 credits per second), consented GIF face swaps (25 credits), and meme face swaps (3 credits) via UseMo MCP, CLI, or REST API. Requires explicit consent_confirmed=true for adult non-NSFW media.
---

# UseMo UGC Ads & Consented Face Swaps (Job 7)

Produce consented reaction GIF swaps (`usemo_gif_face_swap`, outputs MP4), brand-voiced meme swaps (`usemo_meme_face_swap`), creator-style 9:16 UGC videos (`usemo_create_ugc_video`), and Re-Cast clips where a photo performs the moves in a video (`usemo_recast_video`).

Canonical references:
- Job guide: `https://usemo.com/jobs/ugc-and-face-swap`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Identity & Likeness Authorization Policy: `docs/LIKENESS-AND-CONSENT.md`
- Hosted MCP: `https://api.usemo.com/mcp` | Local stdio MCP: `npx -y @usemo.com/mcp`

## 1. End-to-End Tool Sequence

1. **Inspect workspace and credits (read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to verify active plan, `credits_remaining`, and concurrency limits.
2. **Confirm explicit adult likeness authorization before calling any of these tools:**
   Verify with the user that the depicted person is a consenting adult who has granted permission for this use, and that all media is non-NSFW. Never set `consent_confirmed: true` without explicit confirmation from the user.
3. **Estimate cost before spending (read-only):**
   Call `usemo_estimate_cost` with `operation: "gif_face_swap"` (`25` cr), `operation: "meme_face_swap"` (`3` cr), `operation: "ugc_video"` with `lines`, or `operation: "recast"` with `duration_sec`. For the exact price use `usemo_quote_ugc_video` or `usemo_quote_recast`.
4. **Submit the job with an idempotency key:**
   - **Reaction GIF face swap (`25` credits, outputs MP4):**
     Call `usemo_run_tool` with `usemo_gif_face_swap` (`POST /api/v1/video/gif-face-swap`) with `gif_url`, `source_face_url`, `consent_confirmed: true`, and `idempotency_key`.
   - **Meme face swap (`3` credits, outputs image):**
     Call `usemo_run_tool` with `usemo_meme_face_swap` (`POST /api/v1/image/meme-face-swap`) with `source_face_url`, `meme_template_url`, `consent_confirmed: true`, optional `caption` / `meme_name` / `brand_id`, and `idempotency_key`.
   - **UGC creator video (from `35` credits, outputs MP4):**
     Call `usemo_run_tool` with `usemo_create_ugc_video` (`POST /api/v1/video/ugc`) with `ugc_format`, `lines`, one presenter, `expected_credits` from the quote, and `idempotency_key`. See section 6. If the user has only a one-line brief and no script, `usemo_create_video` still makes a video from the brief.
   - **Re-Cast motion transfer (from `4` credits per second, outputs MP4):**
     Call `usemo_run_tool` with `usemo_recast_video` (`POST /api/v1/video/shadow-clone`) with `reference_video`, `subject_image`, `duration_sec`, `consent_confirmed: true`, and `idempotency_key`. See section 7.
5. **Poll asynchronously to completion:**
   Call `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) with `job_id` and bounded `wait_sec` (e.g. `wait_sec: 60`, `poll_interval_sec: 5`). Record `asset_id` and output URL on completion.

## 2. Published Credit Pricing

- **Meme face swap (`usemo_meme_face_swap`):** `3` credits (~`$0.08` at Pro `$0.025`/credit).
- **GIF face swap (`usemo_gif_face_swap`):** `25` credits (~`$0.63` at Pro `$0.025`/credit; up to `6` GIF swaps on Free `150` starting credits).
- **UGC creator video (`usemo_create_ugc_video`):** priced by speech length, the same in every format: `35` cr up to 5 s, `75` up to 15 s, `100` up to 30 s, `150` up to 45 s, `200` up to 60 s.
- **Re-Cast (`usemo_recast_video`):** `4` cr/s standard, `6` pro, `12` scene swap, per started second. A 5 s standard clip is `20` credits. Creator plan or higher.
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

## 6. UGC Creator Videos

1. Call `usemo_list_ugc_formats` to see the formats and the media each needs.
2. Call `usemo_quote_ugc_video` with `ugc_format` and `lines` (1 to 6 lines, 60 s of speech at most). Quoting is free and needs no photo.
3. Confirm the price with the user, then call `usemo_create_ugc_video` with the same fields plus one presenter, `expected_credits`, and `idempotency_key`.

| `ugc_format` | Media needed |
|---|---|
| `testimonial`, `hook_ad` | None |
| `product_showcase`, `makeup`, `unboxing` | 1 to 2 `product_asset_ids` |
| `grwm` | 0 to 4 `product_asset_ids` |
| `street_interview` | 0 or 1 `product_asset_ids`; prefix lines with `Host:` and `Guest:` |
| `green_screen` | `background_asset_id` |
| `before_after` | `before_asset_id` and `after_asset_id` |

- Presenter: one of `face_image_url`, `face_asset_id`, or `twin_id`. A photo requires `consent_confirmed: true`. A `twin_id` uses its recorded consent.
- Product, background, and before/after media must be workspace asset IDs. Find them with `usemo_list_assets`, or upload with `POST /api/v1/assets/upload`.
- Omit `voice_id` to match a voice automatically. If the price changed since the quote, `expected_credits` makes the request fail with HTTP `409` and nothing is charged.

## 7. Re-Cast (Shadow Clone)

The person, pet, or character in `subject_image` performs the moves from `reference_video`. Each input is a workspace asset ID or a public HTTPS URL.

- Set `duration_sec` to the reference video's length, rounded up: 3 to 30 s, at most 15 s on the Creator plan. A longer video is refused.
- `tier`: `standard` (720p), `pro` (1080p), or `scene_swap` (puts the subject into the video's own scene).
- `subject_class`: `human`, `animal`, or `character`. For pets, `pet_style: "meme"` stands the pet upright.
- `character_orientation: "image"` keeps the photo's framing for portraits and close-ups, up to 10 s.
- Set `lip_sync_audio: true` when the clip has speech or singing.
- `consent_confirmed: true` is required on every request. Ask the user to confirm they may use both files and that every real person shown or heard is a consenting adult.
