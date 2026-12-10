# Tier 1 Submission Packet 3: Anthropic Claude Directory & Marketplace

- **Submission Console:** `https://claude.ai/directory/manage`
- **Plugin Manifests in Repo:** `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`
- **Tracks to Submit:**
  1. **Remote MCP Connector** (for Claude Web, Claude Desktop, Claude Mobile, and Claude Cowork)
  2. **Claude Code Plugin Bundle** (`gaufire/usemo-mcp`: MCP + 15 Agent Skills + 4 SEP-1865 MCP Apps)

## 1. Connector Form Fields

- **Connector Name:** `UseMo`
- **Publisher:** `UseMo` (`https://usemo.com`)
- **Category:** `Design & Creative` / `Marketing & Productivity`
- **Remote MCP Server URL:** `https://api.usemo.com/mcp`
- **Supported Protocol Versions:** `2026-07-28`, `2025-11-25`, `2025-06-18` (unauthenticated `server/discover` enabled)
- **Authentication:** OAuth 2.1 + PKCE + Dynamic Client Registration + OAuth CIMD (`private_key_jwt`)
  - Protected Resource Metadata: `https://api.usemo.com/.well-known/oauth-protected-resource/mcp`
  - Authorization Server Metadata: `https://api.usemo.com/.well-known/oauth-authorization-server`
- **SEP-1865 MCP Apps (`io.modelcontextprotocol/ui`):**
  - `ui://usemo/asset-gallery` - Interactive preview gallery with aspect-ratio badges, download links, and 1-click Remix / Upscale / Generate Variant (`ui/message`)
  - `ui://usemo/brand-kit-picker` - Visual Brand Kit selector pushing `brand_kit_id` into Claude context (`ui/update-model-context`)
  - `ui://usemo/storyboard-director` - Shot-by-shot video storyboard with QC badges and per-shot Regenerate (`ui/message`)
  - `ui://usemo/batch-grid` - Multi-format ad campaign grid with compliance tags and Bulk Export Manifest

## 2. Tool Annotations & Safety Posture Summary

- **Read-only tools (`readOnlyHint: true, destructiveHint: false`):** `usemo_whoami`, `usemo_get_capabilities`, `usemo_estimate_cost`, `usemo_get_brand_context`, `usemo_list_brand_kits`, `usemo_suggest_ideas`, `usemo_get_job`, `usemo_list_assets`, `usemo_get_started`, `usemo_discover_tools`, `usemo_openapi_get`.
- **Reversible workspace context tools (`brand:write`):** `usemo_learn_context`.
- **Credit-metered generation tools (`destructiveHint: true` / `generate:write`):** `usemo_create_video`, `usemo_talking_head`, `usemo_script_to_video`, `usemo_render_twin`, `usemo_generate_image`, `usemo_create_profile_pic`, `usemo_gif_face_swap`, `usemo_meme_face_swap`, `usemo_create_ads_campaign`, `usemo_create_social_post`.
- Every metered tool accepts `idempotency_key` so retries never double-charge, and automated quality gates refund rejected outputs at `$0`.

## 3. Reviewer Instructions & Test Prompts

Provide the non-MFA `marketplace-review@usemo.com` account from `00-reviewer-account-and-preflight.md` plus these verification prompts:
1. `Check my UseMo workspace credit posture and show my saved Brand Kits.` -> Renders `ui://usemo/brand-kit-picker`.
2. `Show my completed workspace assets.` -> Renders `ui://usemo/asset-gallery` with aspect-ratio badges and Remix/Upscale actions.
3. `Quote the credit cost for a 4-format paid social ad campaign, then create a 1-format Instagram square ad for Northstar Coffee.` -> Quotes `160` vs `40` credits first, then renders in `ui://usemo/batch-grid`.
