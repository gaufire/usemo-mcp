# Tier 1 Submission Packet 1: Meta Muse Verified Connectors

- **Submission Console:** `https://platform.muse.ai` (docs: `https://platform.muse.ai/docs`)
- **Listing Type:** Poppy 1.0 Company Manifest + OAuth 2.1 CIMD / `private_key_jwt` + Remote Streamable HTTP MCP

## 1. Protocol Endpoints Auto-Checked by Meta Muse

- **Company Manifest (`poppy.json`):** `https://usemo.com/.well-known/poppy.json`
- **Apex Protected Resource Metadata (RFC 9728):** `https://usemo.com/.well-known/oauth-protected-resource`
- **Authorization Server Metadata (RFC 8414):** `https://api.usemo.com/.well-known/oauth-authorization-server` (issuer: `https://api.usemo.com`)
- **Token Endpoint (`private_key_jwt` `ES256` & `PS384`):** `https://api.usemo.com/mcp/token`
- **Revocation Endpoint:** `https://api.usemo.com/mcp/revoke`
- **Direct Sign-In Authorization Endpoint:** `https://api.usemo.com/mcp/authorize` (supports company-wide sign-in with omitted `resource`, issuing audience-bound tokens per `resource` at `/mcp/token`)

## 2. Registered Interfaces in `poppy.json`

1. `https://api.usemo.com/mcp` - Unified Creative Studio MCP Server (14 curated core tools + 53 extended = 67 total)
2. `https://api.usemo.com/mcp/brand` - Brand Hub, Brand Kit Picker, and consented AI twin MCP server (8 tools)
3. `https://api.usemo.com/mcp/video` - Storyboard planning, talking-head presenter, and script-to-video MCP server (9 tools)
4. `https://api.usemo.com/mcp/studio` - Studio product photography, corporate headshots, and consented swaps MCP server (9 tools)
5. `https://api.usemo.com/mcp/collateral` - Multi-format paid social ad packs, social graphics, decks, and outreach MCP server (9 tools)
6. `https://api.usemo.com/openapi.json` - OpenAPI 3.1 REST specification

## 3. Plain-Language Scopes & `scope_hints`

- **`read`** (`effect: "none"`, `personal_data: true`): Read workspace profile, remaining credit balance, Brand Hub context, digital twins, generation jobs, and output assets without spending credits or modifying workspace data.
- **`brand:write`** (`effect: "reversible"`, `personal_data: false`): Update workspace Brand Hub context from public URLs, manage brand preferences, and register webhooks without spending generation credits.
- **`generate:write`** (`effect: "irreversible"`, `personal_data: true`): Submit credit-metered image, talking-head video, ad campaign, headshot, outreach, and consented face-swap generation jobs, or finalize and cancel jobs. Completed renders spend workspace credits (failed quality checks refund automatically at `$0`).
- **`usemo`** (`effect: "irreversible"`, `personal_data: true`): Full workspace creative access across read, Brand Hub updates, and credit-metered generation jobs.

## 4. Data Processing & Safety Questionnaire Answers

- **Does the connector process biometric or likeness media?** Optional. Product photography, ad packs, social posts, and stock presenters require zero user likeness uploads. Custom headshots, AI presenter twins, and meme/GIF face swaps require explicit adult consent (`consent_confirmed=true`) per `docs/LIKENESS-AND-CONSENT.md`.
- **Are customer workspace assets used to train foundation models?** No. Workspace uploads and Brand Kits are scoped to the customer's workspace.
- **Does the connector charge payment cards directly inside agent sessions?** No. Paid tools deduct from existing workspace credits (`150` free starting credits on new accounts; `$0` automatic refund on failed quality checks).
- **Non-MFA Test Credentials:** Provide the dedicated `marketplace-review@usemo.com` sandbox credentials from `00-reviewer-account-and-preflight.md` and keep the account active permanently for Meta Muse continuous health probes.
