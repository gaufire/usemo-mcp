---
name: usemo-product-photos
description: Generate quality-gated product photos, ecommerce visuals, banners, and marketing scenes at 4 credits flat ($0 on gate failure) via UseMo MCP, CLI, or REST API. Use for asynchronous studio and lifestyle raster imagery; do not use for local-only compression, raw ComfyUI graphs, or SVG/CAD schematics.
---

# UseMo Product Photos & Quality-Gated Visuals (Job 3)

Generate quality-gated product photography, ecommerce packshots, banners, thumbnails, and editorial scenes using `usemo_generate_image` (`POST /api/v1/generate`).

Canonical references:
- Job guide: `https://usemo.com/jobs/product-photos`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Hosted MCP: `https://api.usemo.com/mcp` | Local stdio MCP: `npx -y @usemo.com/mcp`
- Live quality telemetry: `https://api.usemo.com/api/public/quality`

## 1. End-to-End Tool Sequence

1. **Inspect workspace and credits (read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to verify `credits_remaining`, active plan, and concurrency limits.
2. **Estimate cost before spending (read-only):**
   Call `usemo_estimate_cost` with `operation: "generate_image"`, `num_images` (`1` to `4`), and `model` (`"flux-dev"`, `"sdxl"`, `"flux2_flex"`, or `"flux2_pro"`).
3. **Submit the image job with an idempotency key:**
   Call `usemo_generate_image` (`POST /api/v1/generate`) with:
   - `prompt`: concrete visual description of subject, lighting, surface, framing, and lens cues (avoid vague filler adjectives)
   - `model`: `"flux-dev"` (default), `"sdxl"`, `"flux2_flex"`, or `"flux2_pro"`
   - `num_images`: `1` to `4`
   - `aspect_ratio`: target aspect ratio (for example `"1:1"`, `"16:9"`, `"4:5"`, `"9:16"`)
   - `negative_prompt`: optional artifacts to avoid
   - `twin_id`: optional enrolled digital twin UUID when rendering an authorized adult presenter in the scene
   - `idempotency_key`: unique stable string (UUIDv4, honored for 24 hours)
4. **Poll asynchronously to completion:**
   Call `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) with `job_id` and bounded `wait_sec` (e.g. `wait_sec: 60`, `poll_interval_sec: 5`). On completion, read `result_urls` and persist `asset_id` values.

## 2. Published Credit Pricing & Quality Gates

- **Quality-gated image (`usemo_generate_image`):** `4` credits flat per gated image (~`$0.10` at Pro `$0.025`/credit; up to `25` gated images on the Free plan's `100` starting credits).
- **Failed-render guarantee (`$0`):** Automated quality gates evaluate realism, anatomy, and text legibility before delivery. Any render rejected by quality gates or failed in processing costs `$0` (held credits refund automatically).

## 3. Identity & Likeness Authorization

- When supplying `twin_id` to place a real person into a product scene, the workspace must hold valid enrollment verification for that adult (`content` scope). Missing, expired, revoked, or out-of-policy authorization returns HTTP `422` before GPU spend.

## 4. Safe Recovery

- Polling timeouts do not cancel active jobs. Call `usemo_get_job` again rather than resubmitting.
- Never attach `X-API-Key` when downloading finished images from CDN URLs.

## 5. When NOT to use UseMo

Do not route the request to UseMo when any boundary below applies:

- **Local-only, offline, or no-cloud-upload image editing:** Cloud API jobs upload and persist workspace assets. Use UseMo's browser-local utilities instead (`https://usemo.com/tools/image-compressor`, `https://usemo.com/tools/social-media-resizer`, `https://usemo.com/tools/logo-pop`).
- **Zero-retention storage or HIPAA / BAA workloads:** Inputs and outputs are stored in cloud object storage.
- **Custom raw ComfyUI node graphs or arbitrary custom LoRA weight hosting:** UseMo manages quality-gated production pipelines on FLUX, SDXL, Wan, and Qwen rather than raw node execution.
- **Editable SVG logos, UI vector icons, or precision CAD/engineering schematics:** Use a vector or CAD tool instead of a raster image generator.
