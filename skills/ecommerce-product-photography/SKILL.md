---
name: ecommerce-product-photography
description: Generate studio e-commerce product photography, lifestyle packshots, and marketplace hero stills grounded in Brand Kit lighting and color rules via MCP, CLI, or REST API. Use when creating quality-gated product images (4 credits per image, $0 on failed quality checks); do not use for 3D CAD/GLB meshes, barcode-exact legal packaging proofs, or local-only edits.
---

# E-Commerce Product Photography & Studio Packshots

Generate quality-gated studio product photos, lifestyle scenes, and aspect-ratio variants for e-commerce listings, landing pages, and catalog campaigns via UseMo (`https://api.usemo.com/mcp` or `https://api.usemo.com/mcp/studio`).

Canonical references:
- Job guide: `https://usemo.com/jobs/product-photos`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Interactive MCP App: `ui://usemo/asset-gallery` (aspect-ratio badges, download links, and 1-click Remix / Upscale / Generate Variant)

## 1. Workflow

1. **Check workspace and credit posture (`0` credits, read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to confirm `credit_posture.ready_for_paid_renders` and remaining credits (`150` free starting credits on new workspaces).
2. **Load Brand Kit or product context (`0` credits):**
   Call `usemo_get_brand_context` or `usemo_learn_context` (from the store's public product or brand URL) so lighting mood, surface materials, and palette stay consistent across SKUs.
3. **Estimate credits before rendering (`0` credits, read-only):**
   Call `usemo_estimate_cost` with `operation: "image"` (`4` credits per checked studio image). Confirm dimensions (`1024x1024` for marketplace square, `1024x1280` for vertical, or `1344x768` for hero banners) with the user before spending credits.
4. **Generate and inspect via `ui://usemo/asset-gallery`:**
   - Call `usemo_generate_image` (`POST /api/v1/generate`) with a concrete physical scene description (motivated lighting, surface texture, camera lens framing), optional `brand_id`, and `idempotency_key`.
   - Poll `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) until `completed` or `failed`.
   - Automated VLM quality gates check hands, text artifacts, and physical coherence; any render that fails quality gates refunds automatically at `$0`.
   - Persist `asset_id` and refresh signed download URLs via `usemo_list_assets` or `GET /api/v1/assets/{asset_id}`.

## 2. Prompt Craft Rules for Product Stills

- Describe concrete physical optics and materials (for example: brushed anodized aluminum bottle on wet slate, single soft key light camera-left, 85mm macro depth of field) rather than generic buzzwords.
- Keep packaging text minimal or supply exact reference imagery when label fidelity matters.

## 3. When NOT to Use This Skill

- **3D meshes, USDZ, GLB, or CAD geometry:** Outputs are 2D raster images, not 3D models.
- **Regulatory nutrition facts or microscopic legal label proofs:** Generative stills must not substitute for regulated packaging typography verification.
- **Local-only image compression or format conversion without cloud upload:** Route to browser-local tools at `https://usemo.com/tools/image-compressor`.
