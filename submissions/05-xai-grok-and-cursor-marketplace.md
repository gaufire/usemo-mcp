# Tier 1 Submission Packet 5: xAI Grok Bot & Cursor / Grok Build Marketplace

Submit **both** routes because Route 1 covers Grok Bot + Grok Build org connectors while Route 2 powers the open-source Cursor / Grok Build IDE plugin marketplace.

---

## Route 1: xAI Grok Bot Plugin Submission

- **Submission Form:** `https://grok.com/marketplace/submit-a-plugin`
- **Config in Repo:** `.grok/config.toml` and `plugin.json`
- **Form Fields:**
  - **Organization Name:** `UseMo`
  - **Work Email:** `support@usemo.com`
  - **Plugin Name:** `UseMo Creative Studio`
  - **Public Repository:** `https://github.com/gaufire/usemo-mcp`
  - **Remote Streamable HTTP MCP Endpoint:** `https://api.usemo.com/mcp`
  - **Focused Domain MCP Endpoints:**
    - `https://api.usemo.com/mcp/brand`
    - `https://api.usemo.com/mcp/video`
    - `https://api.usemo.com/mcp/studio`
    - `https://api.usemo.com/mcp/collateral`
  - **Authentication:** OAuth 2.1 + PKCE (`https://api.usemo.com/.well-known/oauth-authorization-server`) or `X-API-Key`
  - **Summary:** `Generate quality-gated talking-head videos, studio product photos, corporate headshots, Brand-Kit-grounded ad packs, and personalized outreach videos with automatic $0 refunds on failed quality checks.`

---

## Route 2: Cursor / Grok Build IDE Marketplace

- **Submission Form:** `https://cursor.com/marketplace/publish`
- **Manifest in Repo:** `.cursor-plugin/plugin.json` (open-source MIT license in `LICENSE`)
- **Included Components Verified on Every Release:**
  1. **Remote MCP Server (`mcp.json`):** `https://api.usemo.com/mcp` (14 core tools + 53 extended via `usemo_discover_tools` = 67 total, plus 1-click install link `https://cursor.com/link/mcp/install?name=usemo&config=eyJ1cmwiOiJodHRwczovL2FwaS51c2Vtby5jb20vbWNwIn0%3D`).
  2. **4 SEP-1865 Creative Studio MCP Apps (`ui://usemo/*`):** `asset-gallery`, `brand-kit-picker`, `storyboard-director`, and `batch-grid` (dark/light IDE theme CSS vars `--mcp-*` and `--vscode-*`).
  3. **Opt-In Workspace Rule (`rules/usemo.mdc`):** Preflight `usemo_whoami` + `usemo_estimate_cost`, idempotency keys, bounded polling, and likeness consent guardrails.
  4. **15 Agent Skills (`skills/`):** 4 unbranded problem-named skills (`on-brand-ad-creative`, `ecommerce-product-photography`, `ai-video-storyboard`, `brand-lora-assets`) + 11 canonical `usemo-*` workflow skills.
