---
name: on-brand-ad-creative
description: Generate on-brand paid social ad creative packs (Instagram 1:1, Stories 9:16, YouTube 16:9, LinkedIn) and social post graphics grounded in a Brand Kit via MCP, CLI, or REST API. Use when a user needs ready-to-upload raster ad variants with pre-spend claim checks; do not use for editable Figma/Canva/SVG source files or direct ad-manager scheduling.
---

# On-Brand Ad Creative & Multi-Format Campaign Packs

Turn a product hook, call to action, and Brand Kit into aspect-ratio-native paid social ad creatives and social graphics using UseMo (`https://api.usemo.com/mcp`, `npx -y @usemo.com/mcp`, or `@usemo.com/sdk`).

Canonical references:
- Job guide: `https://usemo.com/jobs/ad-creatives-batch`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Interactive MCP Apps: `ui://usemo/brand-kit-picker` and `ui://usemo/batch-grid`

## 1. Workflow

1. **Preflight identity and credit posture (`0` credits, read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to verify the workspace, plan tier, and `credit_posture.credits_remaining` (new accounts include `150` free starting credits).
2. **Ground in Brand Kit memory (`0` credits):**
   - Inspect saved Brand Kits via `usemo_list_brand_kits` or `usemo_get_brand_context` (renders `ui://usemo/brand-kit-picker` in MCP Apps hosts so the user can pin `brand_kit_id`).
   - If the workspace has no Brand Kit yet and the user provides a public website URL, call `usemo_learn_context` (`POST /api/v1/context/sources/website`, `0` credits) to extract palette, typography, product facts, and tone.
3. **Quote exact credits before spending (`0` credits, read-only):**
   Call `usemo_estimate_cost` with `operation: "ads_campaign"` (or `"social_post"`) and present the credit math before rendering:
   - Single-format ad quickstart (`formats: ["instagram_square"]`): `25` credits (fits inside the `150`-credit Free sandbox).
   - Full 4-format campaign pack (`["instagram_square", "stories", "youtube", "linkedin"]`): `100` credits (`25` credits per format; also fits inside the `150`-credit Free sandbox).
   - Standalone social post graphic (`usemo_create_social_post`): `2` credits.
4. **Render with idempotency and review in the Batch Grid:**
   - Call `usemo_create_ads_campaign` (`POST /api/v1/collateral/ads-campaign`) with `hook`, `cta`, `visual_context`, `formats`, optional `brand_id`, and `idempotency_key`.
   - Deterministic claim checking runs before queueing: unverifiable medical, legal, or financial promises return HTTP `422` at `0` credits so you can revise the copy safely.
   - Poll each format's `job_id` via `usemo_get_job` (`GET /api/v1/jobs/{job_id}`). Failed or quality-gate-rejected renders refund automatically at `$0`.

## 2. When NOT to Use This Skill

- **Editable Figma, Canva, Illustrator, PSD, or SVG vector files:** Outputs are rendered raster PNG/JPG creatives, not layered design source files.
- **Direct ad-account publishing or bid management:** Outputs are downloadable creative assets; uploading and trafficking happen in Meta Ads Manager, Google Ads, or LinkedIn Campaign Manager.
- **Local-only resizing without cloud upload:** Use browser-local tools (`https://usemo.com/tools/social-media-resizer`) when files must stay on-device.
- **HIPAA / BAA or zero-retention regulated data:** Workspace assets are stored in cloud object storage.
