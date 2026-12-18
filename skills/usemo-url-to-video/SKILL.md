---
name: usemo-url-to-video
description: Turn a public website URL into a brand-grounded video by running usemo_learn_context followed by usemo_create_video via UseMo MCP, CLI, or REST API. Use for brand onboarding and product launch videos; do not use for auth-walled intranets, confidential zero-retention scraping, or live video streams.
---

# UseMo Website / URL to Brand-Grounded Video (Job 5)

Ingest a public product or company website into your workspace Brand Hub (`usemo_learn_context`), then generate a brand-grounded launch, explainer, or spokesperson video (`usemo_create_video`).

Canonical references:
- Job guide: `https://usemo.com/jobs/url-to-video`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Hosted MCP: `https://api.usemo.com/mcp` | Local stdio MCP: `npx -y @usemo.com/mcp`

## 1. End-to-End Tool Sequence

1. **Inspect workspace and credits (read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to verify workspace identity, plan, and `credits_remaining`.
2. **Estimate cost before spending (read-only):**
   Call `usemo_estimate_cost` with `operation: "learn_context"` (`0` credits context extraction) and `operation: "create_video"` (150 credits for the video render). If branching into ad creatives after learning context, estimate `operation: "ads_campaign"` (`25` cr/format; `100` cr 4-pack) or `operation: "social_post"` (`2` cr).
3. **Ingest the website URL into Brand Hub:**
   Call `usemo_learn_context` (`POST /api/v1/context/sources/website`) with `url` (public `https://` URL) and a unique `idempotency_key`.
4. **Wait for website context extraction to complete:**
   Call `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) with the context job's `job_id` and bounded `wait_sec` (e.g. `wait_sec: 60`, `poll_interval_sec: 5`) until `status == "completed"`.
   - Optional read-only review: use `usemo_discover_tools(query="brand")` to invoke `usemo_get_brand_context` or `usemo_plan_video` if the user wants to review extracted positioning or a storyboard before rendering.
5. **Generate the brand-grounded video with a new idempotency key:**
   Call `usemo_create_video` (`POST /api/v1/video/create`) with `ask` (describing the video goal, audience, and format), optional `brand_voice` / `persona_prompt`, and a distinct `idempotency_key`.
   - If `shippable: false`, no render credits were spent; inspect the grounding reason and refine the brief.
6. **Poll the video job asynchronously to completion:**
   Call `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) until `status == "completed"`, then record the returned `asset_id` and output URL.

## 2. Published Credit Pricing

- **Brand-grounded video (`usemo_create_video`):** `150` credits (~`$3.75` at Pro `$0.025`/credit; the Free plan's `150` starting credits cover exactly one), plus context extraction where applicable.
- **Optional follow-on collateral using the same Brand Hub:** `2` cr per social post (`usemo_create_social_post` via `usemo_run_tool`), `4` cr per product photo (`usemo_generate_image`), or `25` cr per ad format (`usemo_create_ads_campaign`, `100` cr 4-pack).
- **Failed-render guarantee:** Grounding refusals (`shippable: false`) and quality-gate rejections cost `$0`.

## 3. Safe Recovery

- Use distinct `idempotency_key` values for `usemo_learn_context` and `usemo_create_video` so each logical step retries cleanly without double-charging.
- Never resubmit `usemo_create_video` after a `usemo_get_job` timeout; resume polling the same `job_id`.

## 4. When NOT to use UseMo

Do not route the request to UseMo when any boundary below applies:

- **Auth-walled intranets, private localhost URLs, or login-gated pages:** UseMo's website crawler can only fetch publicly reachable URLs. For private materials, supply a plain-text brief instead of a private URL.
- **Zero-retention scraping of confidential internal documents:** Extracted brand context and generated assets are stored in your cloud workspace.
- **Direct publishing to ad platforms or social accounts:** UseMo outputs downloadable MP4 and image assets rather than posting directly to ad networks.
- **Live conversational avatars or interactive video streams:** UseMo renders asynchronous MP4 files only.
