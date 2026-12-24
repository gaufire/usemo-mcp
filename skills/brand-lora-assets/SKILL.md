---
name: brand-lora-assets
description: Manage Brand Kits, persistent visual style memory, consented AI presenter twins, and LoRA-grounded asset generation via MCP, CLI, or REST API. Use when locking colors, typography, logo rules, or registered twin/style identities across recurring image and video batches; do not use without explicit likeness consent or when raw downloadable .safetensors weights are required.
---

# Brand Kit Memory, Registered Twins & LoRA-Grounded Assets

Keep recurring images, corporate headshots, and presenter videos locked to one workspace Brand Kit and registered LoRA / digital-twin identity via UseMo (`https://api.usemo.com/mcp` or `https://api.usemo.com/mcp/brand`).

Canonical references:
- Job guides: `https://usemo.com/jobs/ai-presenter-digital-twin` and `https://usemo.com/jobs/corporate-headshots`
- Consent policy: `https://github.com/gaufire/usemo-mcp/blob/main/docs/LIKENESS-AND-CONSENT.md`
- Interactive MCP Apps: `ui://usemo/brand-kit-picker` and `ui://usemo/asset-gallery`

## 1. Workflow

1. **Inspect workspace, plan, and LoRA/twin eligibility (`0` credits, read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to check `limits.lora_training`, active plan tier, and `credit_posture.credits_remaining`.
2. **Select or ingest a Brand Kit (`0` credits):**
   - Call `usemo_list_brand_kits` (`GET /api/brands`) or `usemo_get_brand_context` (`GET /api/context/profile`). In MCP Apps hosts, `ui://usemo/brand-kit-picker` displays hex swatches, heading/body fonts, logo safe-zone rules, and trained brand LoRAs, and pushes the chosen `brand_kit_id` into model context via `ui/update-model-context`.
   - To bootstrap a workspace from a public website, call `usemo_learn_context` (`0` credits).
3. **Verify consented twin or headshot references:**
   - Before calling `usemo_render_twin`, `usemo_create_profile_pic` (`5` credits), or consented swap tools (`usemo_meme_face_swap` `3` credits, `usemo_gif_face_swap` `25` credits), confirm explicit adult consent (`consent_confirmed=true`).
   - Quote credit cost read-only via `usemo_estimate_cost` before submitting any paid render.
4. **Render with `brand_id` / `twin_id` and `idempotency_key`:**
   Pass the selected `brand_id` (or `twin_id`) and a unique `idempotency_key` on generation calls, then poll `usemo_get_job` (`GET /api/v1/jobs/{job_id}`). Identity and quality gates inspect every output and refund failed renders at `$0`.

## 2. When NOT to Use This Skill

- **Exporting raw `.safetensors` or `.ckpt` LoRA weight files for self-hosted inference:** Trained workspace twins and style adapters run inside UseMo's gated cloud pipeline and are not exported as raw model weights.
- **Any unconsented face, voice, celebrity, or minor likeness:** Strictly prohibited; require `consent_confirmed=true` from the depicted adult or authorized workspace owner.
- **Editable vector brand guidelines PDFs or font file hosting:** Brand Hub stores structured creative rules to ground generation jobs, not raw `.otf`/`.ttf` distribution packages.
