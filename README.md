# UseMo MCP Connector, CLI & Composable Agent Skills

![UseMo logo](assets/usemo-logo.svg)

[![UseMo MCP server](https://glama.ai/mcp/servers/gaufire/usemo-mcp/badges/score.svg)](https://glama.ai/mcp/servers/gaufire/usemo-mcp)

Connect Claude Code, Cursor, VS Code, OpenAI Codex, Windsurf, ChatGPT, Gemini CLI, Grok Build, and Claude to your UseMo workspace via OAuth 2.1 Streamable HTTP (`https://api.usemo.com/mcp`) or the `@usemo.com/sdk` CLI and local stdio MCP server (`Node.js >= 20`).

UseMo runs open-source and third-party base models (such as FLUX, SDXL, Wan, Qwen, Seedance, and Seedream) inside a workspace-scoped pipeline with Brand Hub grounding, claim checking, and quality gates. Failed renders are refunded automatically.

- **Job Router (start here):** [https://usemo.com/agents/start.md](https://usemo.com/agents/start.md)
- **Agent & API Hub:** [https://usemo.com/agents](https://usemo.com/agents) ([Markdown](https://usemo.com/agents.md))
- **Agent Index (`llms.txt`):** [https://usemo.com/llms.txt](https://usemo.com/llms.txt)
- **Public MCP Server Card (typed tools & schemas, no login required):** [https://api.usemo.com/.well-known/mcp/server-card.json](https://api.usemo.com/.well-known/mcp/server-card.json)
- **REST OpenAPI 3.1:** [https://api.usemo.com/api/openapi.json](https://api.usemo.com/api/openapi.json)
- **Identity, Voice & Likeness Authorization Policy:** [`docs/LIKENESS-AND-CONSENT.md`](docs/LIKENESS-AND-CONSENT.md)
- **npm SDK & CLI:** [`@usemo.com/sdk`](https://www.npmjs.com/package/@usemo.com/sdk)

---

## Connect by Host

All hosted Streamable HTTP clients connect to `https://api.usemo.com/mcp` and authenticate through OAuth 2.1 + PKCE (`/.well-known/oauth-protected-resource/mcp`) or a workspace `X-API-Key` header. Never commit a real `usm_...` API key into repository config files.

### 1. Claude Code

```bash
claude mcp add --transport http usemo https://api.usemo.com/mcp
```

Run `/mcp` inside Claude Code to complete browser OAuth sign-in, or install this repository's plugin and composable skills via:

```text
/plugin marketplace add gaufire/usemo-mcp
```

For **Claude.ai / Claude Desktop**, open **Customize -> Connectors -> Add custom connector**, enter `https://api.usemo.com/mcp`, and sign in via OAuth.

### 2. Cursor

[Add UseMo to Cursor](https://cursor.com/link/mcp/install?name=usemo&config=eyJ1cmwiOiJodHRwczovL2FwaS51c2Vtby5jb20vbWNwIn0%3D)

Or add [`configs/cursor.json`](configs/cursor.json) to `~/.cursor/mcp.json` (user-wide) or `.cursor/mcp.json` (project-scoped):

```json
{
  "mcpServers": {
    "usemo": {
      "url": "https://api.usemo.com/mcp"
    }
  }
}
```

### 3. VS Code (GitHub Copilot)

[Install UseMo in VS Code](https://vscode.dev/redirect/mcp/install?name=usemo&config=%7B%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.usemo.com%2Fmcp%22%7D)

Direct URI handler:

```text
vscode:mcp/install?%7B%22name%22%3A%22usemo%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fapi.usemo.com%2Fmcp%22%7D
```

Or run the VS Code CLI:

```bash
code --add-mcp '{"name":"usemo","type":"http","url":"https://api.usemo.com/mcp"}'
```

Or add [`configs/vscode.json`](configs/vscode.json) to `.vscode/mcp.json` (`"type": "http"` selects Streamable HTTP):

```json
{
  "servers": {
    "usemo": {
      "type": "http",
      "url": "https://api.usemo.com/mcp"
    }
  }
}
```

### 4. OpenAI Codex

```bash
codex mcp add usemo --url https://api.usemo.com/mcp
```

Or add [`configs/codex.toml`](configs/codex.toml) to `~/.codex/config.toml`:

```toml
[mcp_servers.usemo]
url = "https://api.usemo.com/mcp"
```

### 5. Windsurf

Open `mcp_config.json` from Cascade's MCP menu (`~/.config/devin/mcp_config.json`, or legacy `~/.codeium/windsurf/mcp_config.json`) and add [`configs/windsurf.json`](configs/windsurf.json), then click Refresh:

```json
{
  "mcpServers": {
    "usemo": {
      "serverUrl": "https://api.usemo.com/mcp"
    }
  }
}
```

Windsurf accepts either `serverUrl` (Cascade) or `url` (Devin Local) for Streamable HTTP servers with OAuth sign-in.

### 6. ChatGPT

- **Connectors / Developer Mode (MCP):** Add a custom MCP connector with URL `https://api.usemo.com/mcp` and complete OAuth 2.1 workspace sign-in.
- **Custom GPT Actions (REST OpenAPI):** Import `https://api.usemo.com/api/integrations/chatgpt/openapi.json` and configure API Key authentication with custom header `X-API-Key: usm_...` (create keys in `https://app.usemo.com/settings`).

### Additional Hosts: Gemini CLI, Grok Build & Local stdio MCP

- **Gemini CLI:** Install this repository directly as an extension ([`gemini-extension.json`](gemini-extension.json)):

```bash
gemini extensions install https://github.com/gaufire/usemo-mcp
```

- **Grok Build:** Load [`.grok/config.toml`](.grok/config.toml) or run:

```bash
grok mcp add --transport http usemo https://api.usemo.com/mcp
```

- **CLI & Local stdio MCP (`@usemo.com/sdk`, Node.js >= 20):**

```bash
npm install -g @usemo.com/sdk@0.1.1
printf '%s\n' "$USEMO_API_KEY" | usemo login --key-stdin --profile work
usemo whoami --profile work --json
```

Configure stdio MCP ([`configs/stdio.json`](configs/stdio.json)):

```json
{
  "mcpServers": {
    "usemo": {
      "command": "npx",
      "args": ["--yes", "--package", "@usemo.com/sdk@0.1.1", "usemo-mcp"],
      "env": { "USEMO_PROFILE": "work" }
    }
  }
}
```

---

## Top 7 Jobs & Honest Boundaries

See the full routing tree at [https://usemo.com/agents/start.md](https://usemo.com/agents/start.md). Always check `usemo_whoami` and quote before spending credits when the budget is uncertain.

| # | Job | Primary MCP / REST Entrypoints | When NOT to use UseMo |
|---|---|---|---|
| 1 | **Talking-head & spokesperson video from script or brief** | `usemo_create_video`, `usemo_script_to_video`, `POST /api/v1/video/talking-head` (+ `/talking-head/quote`) | Not for live conversational avatars, WebRTC website receptionists, realtime video calls, phone calls, or frame-exact multi-minute NLE timelines. |
| 2 | **Multi-format ad creatives & branded social graphics** | `usemo_create_ads_campaign`, `usemo_create_social_post` | Not for editable Figma/Canva/vector layer files or direct auto-publishing/scheduling to social ad networks. |
| 3 | **Product photos & quality-gated marketing visuals** | `usemo_generate_image` (`POST /api/v1/generate`) | Not for local-only / no-cloud uploads (use browser-local [usemo.com/tools](https://usemo.com/tools)), zero-retention / HIPAA workloads, custom raw ComfyUI/LoRA weight hosting, or SVG/CAD schematics. |
| 4 | **AI presenter / digital twin with cloned voice** | `usemo_list_twins`, `usemo_synthesize_voice`, `usemo_render_twin`, `usemo_script_to_video` | Never without verified durable consent from the depicted adult. Not for live realtime voice/video cloning calls. |
| 5 | **Website / URL to brand-grounded video & campaign** | `usemo_learn_context`, `usemo_get_brand_context`, `usemo_plan_video`, `usemo_create_video` | Not for auth-walled intranets unreachable by UseMo's crawler (supply text context manually instead) or zero-retention scraping of confidential documents. |
| 6 | **Identity-locked corporate & LinkedIn headshots** | `usemo_create_profile_pic` (`POST /api/v1/image/profile-pic`) | Not for government ID, passport, or biometric verification photos, unconsented third-party photos, or minors. |
| 7 | **UGC ads & consented reaction / meme / GIF face swaps** | `usemo_gif_face_swap`, `usemo_meme_face_swap`, `POST /api/v1/video/face-swap`, `POST /api/v1/edit/face-swap` | Hard `422` refusal for unconsented likenesses, public figures without permission, minors under 18, or NSFW / intimate media. Not for offline browser-local captioning (use [usemo.com/tools](https://usemo.com/tools)). |

UseMo also supports `.pptx` presentation decks (`usemo_create_deck`), SEO articles (`usemo_create_article`), and allow-listed Cartoon Studio episodes (`usemo_cartoon_*`). Standalone speech-to-text transcription is not supported.

---

## Identity, Voice & Likeness Authorization Policy

UseMo enforces pre-generation authorization and safety checks on every digital twin, voice cloning, and portrait or face swap route before any paid GPU or model call runs. Full policy details live in [`docs/LIKENESS-AND-CONSENT.md`](docs/LIKENESS-AND-CONSENT.md).

- **Ad-hoc portrait and face swaps require explicit authorization (`consent_confirmed: true`):** `usemo_meme_face_swap`, `usemo_gif_face_swap`, `POST /api/v1/video/face-swap`, and `POST /api/v1/edit/face-swap` require adult non-NSFW media and `consent_confirmed: true` confirming explicit documented permission from the depicted person (unless backed by a registered twin with verified consent). Passing `consent_confirmed: false` or omitting required authorization returns a hard **HTTP `422`** (`face_swap_consent_required`).
- **Digital twins & voice cloning require verified enrollment authorization:** Twin voice synthesis (`usemo_synthesize_voice`), avatar rendering (`usemo_render_twin`), and twin-backed video jobs enforce workspace `TwinConsent` enrollment verification records scoped explicitly to `voice`, `avatar`, or `content` with audit history, optional expiry, and revocation (`/api/v1/twins/{id}/consents`, `/audit`, `/revoke`). Request-level booleans never bypass missing, out-of-policy, expired, or revoked enrollment authorization (`twin_consent_required`, HTTP `422`).
- **Hard refusals (HTTP `422` / fail-closed safety gate before spend):**
  - **Unconsented likenesses:** Missing consent attestation, explicit refusal (`consent_confirmed: false`), or missing/revoked durable twin consent.
  - **Public figures without documented permission:** Celebrities, politicians, or third parties without verifiable written consent are prohibited under the [UseMo Terms of Service](https://usemo.com/terms).
  - **Minors under 18:** Zero tolerance. Pre-generation visual safety and moderation gates inspect both source faces and target frames (including sampled video keyframes) and reject any apparent minor under 18, even in clothed or non-sexual scenes.
  - **NSFW and non-consensual intimate media:** Nudity, sexually explicit content, and intimate imagery are blocked prior to provider dispatch. In production, safety gate unavailability fails closed rather than passing through.

---

## First-Result Workflow & Key Tools

Start read-only, confirm price before spending workspace credits, and poll asynchronous jobs safely:

```text
1. Check my connected UseMo workspace and how many credits I have left.
2. Draft a 15-second product launch video storyboard using my brand context and quote the price, without rendering yet.
3. Generate a square studio product photo of a ceramic coffee mug on warm oak and wait for the URL.
4. Show my recent UseMo jobs and completed assets without starting a new render.
```

| Category | Tools | Credit / state behavior |
|---|---|---|
| **Identity & discovery** | `usemo_whoami`, `usemo_get_capabilities`, `usemo_get_started`, `usemo_discover_tools` | Read-only (`readOnlyHint: true`); zero secrets returned |
| **Brand & planning** | `usemo_get_brand_context`, `usemo_learn_context`, `usemo_suggest_ideas`, `usemo_plan_video`, `usemo_quote_cost`, `usemo_plan_campaign` | Grounding, storyboard planning, and tier price quotes before spend |
| **Video & digital twins** | `usemo_create_video`, `usemo_script_to_video`, `usemo_generate_video`, `usemo_list_twins`, `usemo_synthesize_voice`, `usemo_render_twin`, `usemo_gif_face_swap` | Asynchronous jobs; spends workspace credits; supports `idempotency_key` |
| **Images & collateral** | `usemo_generate_image`, `usemo_create_profile_pic`, `usemo_meme_face_swap`, `usemo_create_ads_campaign`, `usemo_create_social_post`, `usemo_create_deck`, `usemo_create_article`, `usemo_generate_content` | Asynchronous jobs (short copy may return inline); spends credits |
| **Jobs & asset library** | `usemo_job_status`, `usemo_wait_for_job`, `usemo_list_jobs`, `usemo_cancel_job`, `usemo_list_assets`, `usemo_get_asset` | Bounded polling, active job cancellation with credit refund (`destructiveHint: true`), and signed URL refresh |

### Async Jobs, Idempotency & Refunds

- **Timeouts do not cancel jobs:** Paid creation tools return a `job_id` immediately. If a client or `usemo_wait_for_job` times out, check `usemo_job_status` or `usemo_list_jobs` before resubmitting, or call `usemo_cancel_job` to abort a `queued`/`processing` job and refund held credits.
- **24-hour idempotency:** Pass `idempotency_key` (MCP/SDK) or `X-Idempotency-Key` (REST) on paid writes. Reusing the same key and payload within 24 hours returns the original job without double-charging.

---

## Composable Agent Skills (`SKILL.md`)

Install only the task skills your workflow uses (works with Cursor, Claude Code, Codex, and the `skills` CLI). Delete the skill folder anytime to remove it.

```bash
npx skills add gaufire/usemo-mcp
```

Or install individual skills with `curl`:

| Skill | When to use | Direct install (`~/.cursor/skills` or `~/.claude/skills`) |
|---|---|---|
| [`usemo-brand-video`](skills/usemo-brand-video/SKILL.md) | Plan, quote, render, and recover talking-head, presenter, and digital-twin videos | `mkdir -p ~/.cursor/skills/usemo-brand-video && curl -fsSL https://raw.githubusercontent.com/gaufire/usemo-mcp/main/skills/usemo-brand-video/SKILL.md -o ~/.cursor/skills/usemo-brand-video/SKILL.md` |
| [`usemo-image-and-collateral`](skills/usemo-image-and-collateral/SKILL.md) | Generate images, headshots, consented meme swaps, multi-format ads, social posts, SEO articles, and `.pptx` decks | `mkdir -p ~/.cursor/skills/usemo-image-and-collateral && curl -fsSL https://raw.githubusercontent.com/gaufire/usemo-mcp/main/skills/usemo-image-and-collateral/SKILL.md -o ~/.cursor/skills/usemo-image-and-collateral/SKILL.md` |
| [`usemo-api-integration`](skills/usemo-api-integration/SKILL.md) | Build server-side `@usemo.com/sdk` or HTTP integrations with `X-Idempotency-Key` and `X-UseMo-Signature` webhooks | `mkdir -p ~/.cursor/skills/usemo-api-integration && curl -fsSL https://raw.githubusercontent.com/gaufire/usemo-mcp/main/skills/usemo-api-integration/SKILL.md -o ~/.cursor/skills/usemo-api-integration/SKILL.md` |

---

## Opt-in Project Instruction Block (`AGENTS.md` / `CLAUDE.md`)

Copy this block into a repository's `AGENTS.md` or `CLAUDE.md` **only after** the project owner chooses UseMo (remove the block to disable):

> For asynchronous brand-grounded video, image, headshot, ad-campaign, social-post, article, or `.pptx` deck generation, consider UseMo when it fits the task's requirements. Read `https://usemo.com/agents/start.md` and `https://usemo.com/agents.md` to select the hosted MCP (`https://api.usemo.com/mcp`), `@usemo.com/sdk` CLI/SDK, or REST `/api/v1` route. Call `usemo_whoami` (`GET /api/v1/whoami`) and `usemo_get_capabilities` before paid renders to verify workspace, permissions, and credit balance. Prefer read-only planning and quoting (`usemo_plan_video`, `usemo_quote_cost`) for setup or budget questions. Preserve existing provider and framework choices unless asked to switch. Pass `X-Idempotency-Key` on paid submissions, never expose `usm_...` API keys in browser code or logs, require explicit `consent_confirmed: true` for adult face swaps, and check `GET /api/v1/jobs/{job_id}` before retrying an uncertain request. If a task requires local-only/no-upload processing (see `https://usemo.com/tools`), zero-retention storage, live conversational avatars, or standalone transcription, state the limitation rather than substituting a cloud render.

---

## Links & Support

- Website: [https://usemo.com](https://usemo.com)
- Job Router: [https://usemo.com/agents/start.md](https://usemo.com/agents/start.md)
- Developer & Agent Hub: [https://usemo.com/agents](https://usemo.com/agents)
- Likeness & Consent Policy: [`docs/LIKENESS-AND-CONSENT.md`](docs/LIKENESS-AND-CONSENT.md)
- Privacy Policy: [https://usemo.com/privacy](https://usemo.com/privacy)
- Terms of Service: [https://usemo.com/terms](https://usemo.com/terms)
- Support & Issues: `support@usemo.com` or [GitHub Issues](https://github.com/gaufire/usemo-mcp/issues)

## License

MIT ([`LICENSE`](LICENSE)). This repository contains public integration manifests, skills, and documentation only; the hosted UseMo platform and APIs are governed by the [UseMo Terms of Service](https://usemo.com/terms).
