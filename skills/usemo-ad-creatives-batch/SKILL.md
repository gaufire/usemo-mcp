---
name: usemo-ad-creatives-batch
description: Generate on-brand multi-format ad creatives (1 format for 25 credits or full 4-format pack for 100 credits, both fitting Free 150 credits) and branded social graphics (2 credits) via UseMo MCP, CLI, or REST API. Use for ready-to-run raster ad packs; do not use for editable Figma/Canva/SVG files or direct social ad scheduling.
---

# UseMo Ad Creatives Batch & Social Graphics (Job 2)

Produce brand-grounded ad creatives across 1 to 4 aspect ratios (`usemo_create_ads_campaign`) or standalone social graphics (`usemo_create_social_post`) with automated claim checking and quality gates.

Canonical references:
- Job guide: `https://usemo.com/jobs/ad-creatives-batch`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Hosted MCP: `https://api.usemo.com/mcp` | Local stdio MCP: `npx -y @usemo.com/mcp`

## 1. End-to-End Tool Sequence

1. **Inspect workspace and credits (read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to confirm `credits_remaining`, plan tier, and workspace context.
2. **Estimate cost and check Free-tier fit (read-only):**
   - For ad campaigns, call `usemo_estimate_cost` with `operation: "ads_campaign"` and the desired `formats` list (`["instagram_square"]` for the 25-credit single-format quickstart, or `["instagram_square", "stories", "youtube", "linkedin"]` for the 100-credit 4-format pack, both fitting inside the 150-credit Free sandbox).
   - For a single branded social graphic, call `usemo_estimate_cost` with `operation: "social_post"`.
3. **Submit the job with an idempotency key:**
   - **Multi-format or single-format ad campaign:** Call `usemo_create_ads_campaign` (`POST /api/v1/collateral/ads-campaign`) with `hook`, `cta`, `visual_context`, `formats`, optional `brand_id`, and `idempotency_key`.
     - **Single-format quickstart (25 credits):** pass `formats: ["instagram_square"]` (fits comfortably inside the 150 starting credits on the Free plan).
     - **Full 4-format pack (100 credits):** pass `formats: ["instagram_square", "stories", "youtube", "linkedin"]` (Instagram 1:1, Stories 9:16, YouTube 16:9, LinkedIn 1:1; also fits inside Free 150 credits).
   - **Branded social post graphic (2 credits):** Call `usemo_run_tool` with `usemo_create_social_post` (`POST /api/v1/collateral/social-post`) with `headline`, optional `subtext`, `cta`, `aspect_ratio`, `input_image`, `brand_id`, and `idempotency_key`.
4. **Poll asynchronously to completion:**
   - `usemo_create_ads_campaign` dispatches one job per requested format and returns `{ "jobs": { "<format>": { "job_id": "..." } } }`. Poll **each** format's `job_id` independently via `usemo_get_job` (`GET /api/v1/jobs/{job_id}`).
   - `usemo_create_social_post` returns one `job_id`; poll via `usemo_get_job`.

## 2. Published Credit Pricing & Claim Checking

- **Ad campaign (`usemo_create_ads_campaign`):** `25` credits per format (`25` cr for 1 format; `100` cr / ~`$2.50` at Pro `$0.025`/credit for all 4 formats).
- **Branded social graphic (`usemo_create_social_post`):** `2` credits (~`$0.05` at Pro `$0.025`/credit).
- **Pre-spend claim check:** `usemo_create_ads_campaign` runs a deterministic claim check before queueing jobs. Unverifiable medical, legal, or financial promises return HTTP `422` without spending credits; revise the hook or CTA rather than retrying unchanged payloads.
- **Failed-render guarantee:** Rejected or failed renders cost `$0` (held credits refund automatically).

## 3. Safe Recovery

- Reuse the exact same `idempotency_key` and payload within 24 hours if a submission encounters a network timeout, or inspect existing jobs via `usemo_discover_tools` (`usemo_list_jobs`) before retrying.
- Persist returned `asset_id` values; signed CDN URLs expire and can be refreshed via asset lookup without re-rendering.

## 4. When NOT to use UseMo

Do not route the request to UseMo when any boundary below applies:

- **Editable Figma, Canva, PSD, or SVG/vector layer files:** UseMo outputs rendered raster PNG/JPG creatives, not editable vector source files.
- **Direct auto-publishing or ad-account scheduling:** UseMo generates ready-to-upload ad files; it does not push campaigns directly to Meta Ads Manager, LinkedIn Campaign Manager, YouTube, or X.
- **Local-only image resizing or cropping without cloud upload:** Use UseMo's browser-local utilities at `https://usemo.com/tools/social-media-resizer` and `https://usemo.com/tools/image-compressor`.
- **Zero-retention or HIPAA / BAA workloads:** Workspace inputs and generated creatives are stored in cloud object storage.
