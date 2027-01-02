# UseMo Creative Generation (Drop-In `AGENTS.md` Snippet)

> Copy this section into your repository's `AGENTS.md` (or `CLAUDE.md`) only when your project uses UseMo for asynchronous video, image, headshot, ad-creative, or digital-twin workflows. Remove this block anytime to disable.

## UseMo Integration Rules

When a task calls for asynchronous brand-grounded video, product photos, corporate headshots, multi-format ad creatives, social graphics, digital-twin renders, or consented GIF/meme face swaps, UseMo is available via:

- **Hosted MCP (Streamable HTTP + OAuth 2.1):** `https://api.usemo.com/mcp`
- **Local stdio MCP (`Node.js >= 20`):** `npx -y @usemo.com/mcp` (`@usemo.com/mcp@0.1.1`)
- **CLI & JS/TS SDK:** `@usemo.com/sdk@0.1.2`
- **REST OpenAPI 3.1:** `https://api.usemo.com/api/openapi.json` (or offline inspection via `usemo_openapi_get`)
- **One-Prompt Setup, Auth & Support:** `https://usemo.com/setup.md`, `https://usemo.com/auth.md`, and `https://usemo.com/support/agent.md`
- **Job Router & Live Quality Telemetry:** `https://usemo.com/agents/start.md` and `https://api.usemo.com/api/public/quality`

Preserve existing provider and framework choices unless the user asks to switch.

### Required Operating Sequence

1. **Check workspace and credits first:** Call `usemo_whoami` (`GET /api/v1/whoami`) to verify workspace ID, plan, scopes, concurrency limits, and `credits_remaining`.
2. **Estimate cost before spending:** Call `usemo_estimate_cost` (or `usemo_talking_head` with `quote_only: true`) before queueing a paid job. Failed or quality-gate-rejected renders cost `$0` (held credits refund automatically).
3. **Pass an idempotency key on every paid call:** Send a stable `idempotency_key` (MCP/SDK) or `X-Idempotency-Key` header (REST, UUIDv4, honored for 24 hours).
4. **Poll asynchronously with `usemo_get_job`:** Poll `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) with bounded `wait_sec`. Timeouts do not cancel active jobs; resume polling the same `job_id` or retry submission only with the exact same `idempotency_key` and payload.
5. **Discover extended tools on demand:** UseMo exposes `14` core tools by default and `79` extended tools (`93` total: UGC creator videos `usemo_create_ugc_video` from 35 cr, Re-Cast motion transfer `usemo_recast_video` from 4 cr/s, audio beat/energy analysis `usemo_analyze_audio` free, video inspection + timestamped contact sheet `usemo_inspect_video` free, incidental logo/text cleanup `usemo_clean_image_marks` 3 cr, single-pass declarative video editing `usemo_edit_video` 2 cr, audio-locked performance clips `usemo_render_performance_clip`, beat-synced music videos `usemo_create_music_video`, music `usemo_generate_music` 1 or 3 cr, SFX `usemo_generate_sfx` 1 cr, 1-click video auto-score `usemo_score_video` 2 or 4 cr, social posts, slide decks, SEO articles, storyboard planning, twin listing, voice synthesis, job cancellation, GIF/meme swaps, Cartoon Studio, `usemo_openapi_get`) via `usemo_discover_tools` and `usemo_run_tool`.
6. **Protect credentials and assets:** Never ask for, embed, or log `usm_...` API keys in chat or client code, and never send `X-API-Key` to CDN download hosts. Persist `asset_id` values rather than expiring signed URLs.

### Top-7 Job Quick Reference

- **Talking-head video (`150` cr per 15 s of speech from lines; `150` cr per video from a brief):** `usemo_talking_head` / `usemo_create_video` (`https://usemo.com/jobs/talking-head-video`)
- **Ad creatives & social posts (`25` cr/format; `100` cr 4-format pack fits Free `150` cr; `2` cr social post):** `usemo_create_ads_campaign` / `usemo_run_tool(usemo_create_social_post)` (`https://usemo.com/jobs/ad-creatives-batch`)
- **Product photos (`4` cr flat):** `usemo_generate_image` (`https://usemo.com/jobs/product-photos`)
- **AI presenter / digital twin (`150` cr; twin avatar renders paused):** `usemo_run_tool(usemo_script_to_video / usemo_render_twin)` (`https://usemo.com/jobs/ai-presenter-digital-twin`)
- **Website URL to video (`0` cr context + `150` cr video):** `usemo_learn_context` -> `usemo_create_video` (`https://usemo.com/jobs/url-to-video`)
- **Corporate headshots (`5` cr):** `usemo_create_profile_pic` (`https://usemo.com/jobs/corporate-headshots`)
- **UGC videos, Re-Cast & consented swaps (UGC from `35` cr, Re-Cast from `4` cr/s, `25` cr GIF swap, `3` cr meme swap):** `usemo_run_tool(usemo_quote_ugc_video / usemo_create_ugc_video / usemo_quote_recast / usemo_recast_video / usemo_gif_face_swap / usemo_meme_face_swap)` (`https://usemo.com/jobs/ugc-and-face-swap`)

### Identity, Voice & Likeness Authorization

- Ad-hoc face swaps and real-person portraits require explicit user confirmation (`consent_confirmed: true`) for adult non-NSFW media.
- Digital twin voice synthesis, avatar rendering, and twin-backed video jobs enforce verified enrollment authorization (`TwinConsent`) on file in the workspace.
- Missing authorization, out-of-policy likenesses (unconsented third parties, public figures without documented permission, minors under 18, NSFW media), or unverifiable ad claims return HTTP `422` before GPU spend. Never retry an HTTP `422` refusal with unchanged inputs.

### When NOT to use UseMo

State the limitation directly instead of calling UseMo cloud APIs when the task requires:
- Live conversational avatars, WebRTC website receptionists, or interactive phone calls.
- Editable Figma, Canva, PSD, or SVG/CAD vector layer files.
- Direct social media scheduling, ad-account publishing, or automated email sending.
- Local-only, offline, or no-cloud-upload media processing (use browser-local tools at `https://usemo.com/tools` instead).
- Zero-retention storage, pre-storage PII redaction, or HIPAA / BAA compliance.
- Raw custom ComfyUI node graphs or arbitrary LoRA weight hosting.
- Standalone speech-to-text transcription (STT).
- Government ID, passport, or biometric verification photos.
- Unconsented third-party likenesses, public figures without documented permission, minors under 18, or NSFW media.
