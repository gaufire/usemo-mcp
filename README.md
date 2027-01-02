# UseMo MCP Connector, CLI, Cursor Rule & Composable Agent Skills

![UseMo logo](assets/usemo-logo.svg)

[![UseMo MCP server](https://glama.ai/mcp/servers/gaufire/usemo-mcp/badges/score.svg)](https://glama.ai/mcp/servers/gaufire/usemo-mcp)

Connect Claude Code, Cursor, VS Code, OpenAI Codex, Windsurf, ChatGPT, Gemini CLI, Grok Build, and Claude to your UseMo workspace via OAuth 2.1 Streamable HTTP (`https://api.usemo.com/mcp`), the local stdio MCP server (`npx -y @usemo.com/mcp`, `Node.js >= 20`), or the [`@usemo.com/sdk@0.1.2`](https://www.npmjs.com/package/@usemo.com/sdk) CLI and JS/TS SDK.

UseMo runs open-source and third-party base models (such as FLUX, SDXL, Wan, Qwen, Seedance, and Seedream) inside a workspace-scoped pipeline with Brand Hub grounding, claim checking, and quality gates. Failed or gate-rejected renders are refunded automatically at `$0`.

- **One-Prompt Agent Setup:** [https://usemo.com/setup.md](https://usemo.com/setup.md) ([Auth](https://usemo.com/auth.md) | [Support Guide](https://usemo.com/support/agent.md))
- **Job Router (start here):** [https://usemo.com/agents/start.md](https://usemo.com/agents/start.md)
- **Machine-Readable Catalogs:** [AI Catalog (ARD v1.0)](https://usemo.com/.well-known/ai-catalog.json) | [Agent Skills Index](https://usemo.com/.well-known/agent-skills/index.json) | [API Catalog (RFC 9727)](https://usemo.com/.well-known/api-catalog) | [Agent Docs Search](https://usemo.com/.well-known/search?q=talking+head)
- **Agent & API Hub:** [https://usemo.com/agents](https://usemo.com/agents) ([Markdown](https://usemo.com/agents.md))
- **Agent Index (`llms.txt`):** [https://usemo.com/llms.txt](https://usemo.com/llms.txt)
- **Public MCP Server Card (14 core tools + 79 extended tools = 93 total, no login required):** [https://api.usemo.com/.well-known/mcp/server-card.json](https://api.usemo.com/.well-known/mcp/server-card.json)
- **Personal Agent Protocol (Poppy 1.0 Manifest):** [https://usemo.com/.well-known/poppy.json](https://usemo.com/.well-known/poppy.json)
- **Focused Domain MCP Servers:** `/mcp/brand`, `/mcp/video`, `/mcp/studio`, and `/mcp/collateral` on `https://api.usemo.com`
- **SEP-1865 Creative Studio MCP Apps (`io.modelcontextprotocol/ui`):** `ui://usemo/asset-gallery`, `ui://usemo/brand-kit-picker`, `ui://usemo/storyboard-director`, `ui://usemo/batch-grid`
- **Live Quality Telemetry:** [https://api.usemo.com/api/public/quality](https://api.usemo.com/api/public/quality)
- **REST OpenAPI 3.1:** [https://api.usemo.com/api/openapi.json](https://api.usemo.com/api/openapi.json)
- **Identity, Voice & Likeness Authorization Policy:** [`docs/LIKENESS-AND-CONSENT.md`](docs/LIKENESS-AND-CONSENT.md)
- **npm Packages:** [`@usemo.com/mcp@0.1.1`](https://www.npmjs.com/package/@usemo.com/mcp) (stdio MCP server) | [`@usemo.com/sdk@0.1.2`](https://www.npmjs.com/package/@usemo.com/sdk) (SDK & CLI)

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

For workspace-scoped Cursor agent guidance, drop [`rules/usemo.mdc`](rules/usemo.mdc) into `.cursor/rules/usemo.mdc` (opt-in, `alwaysApply: false`).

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

- **Local stdio MCP (`@usemo.com/mcp@0.1.1`, `Node.js >= 20`):**

```bash
npx -y @usemo.com/mcp
```

Configure stdio MCP ([`configs/stdio.json`](configs/stdio.json)):

```json
{
  "mcpServers": {
    "usemo": {
      "command": "npx",
      "args": ["-y", "@usemo.com/mcp"],
      "env": { "USEMO_PROFILE": "work" }
    }
  }
}
```

- **CLI & JS/TS SDK (`@usemo.com/sdk@0.1.2`, `Node.js >= 20`):**

```bash
npm install -g @usemo.com/sdk@0.1.2
printf '%s\n' "$USEMO_API_KEY" | usemo login --key-stdin --profile work
usemo whoami --profile work --json
```

---

## Top 7 Jobs & Honest Boundaries

See the full routing tree at [https://usemo.com/agents/start.md](https://usemo.com/agents/start.md). Always run `usemo_whoami` -> `usemo_estimate_cost` -> paid job tool with `idempotency_key` -> `usemo_get_job`.

| # | Job & Guide | Primary MCP / REST Entrypoints | Published Credits | When NOT to use UseMo |
|---|---|---|---|---|
| 1 | [**Talking-head & spokesperson video**](https://usemo.com/jobs/talking-head-video) | `usemo_talking_head`, `usemo_create_video`, `POST /api/v1/video/talking-head` (+ `/talking-head/quote`) | `150` cr per 15 s of speech from lines; `150` cr per video from a brief (`$0` on gate failure) | Not for live conversational avatars, WebRTC website receptionists, realtime video calls, phone calls, or frame-exact multi-minute NLE timelines. |
| 2 | [**Multi-format ad creatives & social graphics**](https://usemo.com/jobs/ad-creatives-batch) | `usemo_create_ads_campaign` (social posts via `usemo_run_tool`) | `25` cr/format (`25` cr 1-format quickstart, `100` cr 4-format pack fits Free `150` cr); `2` cr social post | Not for editable Figma/Canva/vector layer files or direct auto-publishing/scheduling to social ad networks. |
| 3 | [**Product photos & quality-gated visuals**](https://usemo.com/jobs/product-photos) | `usemo_generate_image` (`POST /api/v1/generate`) | `4` cr flat (`$0` on gate failure) | Not for local-only / no-cloud uploads (use browser-local [usemo.com/tools](https://usemo.com/tools)), zero-retention / HIPAA workloads, custom raw ComfyUI/LoRA weight hosting, or SVG/CAD schematics. |
| 4 | [**AI presenter / digital twin with cloned voice**](https://usemo.com/jobs/ai-presenter-digital-twin) | `usemo_run_tool` with `usemo_script_to_video(twin_id)` / `usemo_render_twin` (extended: `usemo_list_twins`, `usemo_synthesize_voice`) | `150` cr (`$0` on gate failure; twin avatar renders paused in production with no charge when refused) | Never without verified enrollment authorization from the depicted adult. Not for live realtime voice/video cloning calls. |
| 5 | [**Website / URL to brand-grounded video**](https://usemo.com/jobs/url-to-video) | `usemo_learn_context` -> `usemo_create_video` | `0` cr context crawl + `150` cr video (`25` cr/ad format) | Not for auth-walled intranets unreachable by UseMo's crawler (supply text context manually instead) or zero-retention scraping of confidential documents. |
| 6 | [**Identity-locked corporate & LinkedIn headshots**](https://usemo.com/jobs/corporate-headshots) | `usemo_create_profile_pic` (`POST /api/v1/image/profile-pic`) | `5` cr (`$0` on gate failure) | Not for government ID, passport, or biometric verification photos, unconsented third-party photos, or minors. |
| 7 | [**UGC ads & consented reaction / meme / GIF swaps**](https://usemo.com/jobs/ugc-and-face-swap) | `usemo_run_tool` (`usemo_quote_ugc_video`, `usemo_create_ugc_video`, `usemo_quote_recast`, `usemo_recast_video`, `usemo_gif_face_swap`, `usemo_meme_face_swap`), `POST /api/v1/video/face-swap` | UGC video from `35` cr (`75` up to 15 s); Re-Cast from `4` cr/s; `25` cr GIF swap; `3` cr meme swap | Hard `422` refusal when authorization is missing or out of policy (unconsented likenesses, public figures without permission, minors under 18, NSFW media). Not for offline browser-local captioning (use [usemo.com/tools](https://usemo.com/tools)). |

UseMo also exposes `79` extended tools via `usemo_discover_tools` and `usemo_run_tool`, including UGC creator videos (`usemo_list_ugc_formats`, `usemo_quote_ugc_video`, `usemo_create_ugc_video` → `POST /api/v1/video/ugc`; `35` cr up to 5 s, `75` up to 15 s, `100` up to 30 s, `150` up to 45 s, `200` up to 60 s), Re-Cast motion transfer (`usemo_quote_recast`, `usemo_recast_video` → `POST /api/v1/video/shadow-clone`; `4` cr/s standard, `6` pro, `12` scene swap; Creator plan or higher), free audio beat/energy analysis (`usemo_analyze_audio` → `POST /api/v1/audio/analyze`), free video inspection + labeled timestamped contact sheets (`usemo_inspect_video` → `POST /api/v1/video/inspect`), incidental logo/text cleanup (`usemo_clean_image_marks` → `POST /api/v1/edit/clean-marks`, `3` cr), single-pass declarative video editing (`usemo_edit_video` → `POST /api/v1/video/edit`, `2` cr), audio-locked live performance clips (`usemo_render_performance_clip` → `POST /api/v1/video/performance-clip`), beat-synced multi-shot music videos (`usemo_create_music_video` → `POST /api/v1/video/music-video`, including `2` cr `animatic_only` previews), broadcast-mastered music & 11-language songs (`usemo_generate_music` → `POST /api/v1/audio/music`, `1` cr fast / `3` cr studio), commercial-safe `CC0-1.0` sound effects (`usemo_generate_sfx` → `POST /api/v1/audio/sfx`, `1` cr), 1-click video auto-scoring with timed SFX and sidechain dialogue ducking (`usemo_score_video` → `POST /api/v1/audio/score-video`, `2` cr fast / `4` cr studio), `.pptx` presentation decks (`usemo_create_deck`), social post graphics (`usemo_create_social_post`), SEO articles (`usemo_create_article`), storyboard planning (`usemo_plan_video`), job cancellation with credit refund (`usemo_cancel_job`), twin management (`usemo_list_twins`, `usemo_synthesize_voice`), offline OpenAPI inspection (`usemo_openapi_get`), and Cartoon Studio episodes (`usemo_cartoon_*`).

---

## Identity, Voice & Likeness Authorization Policy

UseMo enforces pre-generation authorization and safety checks on every digital twin, voice cloning, and portrait or face-swap route before any paid GPU or model call runs. Full policy details live in [`docs/LIKENESS-AND-CONSENT.md`](docs/LIKENESS-AND-CONSENT.md).

- **Ad-hoc portrait and face swaps require explicit authorization (`consent_confirmed: true`):** `usemo_talking_head` (real presenter portrait), `usemo_meme_face_swap`, `usemo_gif_face_swap`, `POST /api/v1/video/face-swap`, and `POST /api/v1/edit/face-swap` require adult non-NSFW media and `consent_confirmed: true` confirming explicit permission from the depicted person (unless backed by a registered twin with verified enrollment authorization). Passing `consent_confirmed: false` or omitting required authorization returns a hard **HTTP `422`** (`face_swap_consent_required`).
- **UGC and Re-Cast tools ask for the same confirmation:** `usemo_create_ugc_video` requires `consent_confirmed: true` for a presenter photo and uses the recorded consent for a `twin_id`. `usemo_recast_video` requires `consent_confirmed: true` on every request, confirming the user may use both files and that every real person shown or heard is a consenting adult.
- **Digital twins & voice cloning require verified enrollment authorization:** Twin voice synthesis (`usemo_synthesize_voice`), avatar rendering (`usemo_render_twin`), and twin-backed video jobs enforce workspace `TwinConsent` enrollment verification records scoped explicitly to `voice`, `avatar`, or `content` with audit history, optional expiry, and revocation (`/api/v1/twins/{id}/consents`, `/audit`, `/revoke`). Request-level booleans never bypass missing, out-of-policy, expired, or revoked enrollment authorization (`twin_consent_required`, HTTP `422`).
- **Hard refusals (HTTP `422` / fail-closed safety gate before spend):**
  - **Missing or out-of-policy authorization:** Missing confirmation, explicit refusal (`consent_confirmed: false`), or missing/expired/revoked enrollment authorization.
  - **Public figures without documented permission:** Celebrities, politicians, or third parties without verifiable written consent are prohibited under the [UseMo Terms of Service](https://usemo.com/terms).
  - **Minors under 18:** Zero tolerance. Pre-generation visual safety and moderation gates inspect both source faces and target frames (including sampled video keyframes) and reject any apparent minor under 18, even in clothed or non-sexual scenes.
  - **NSFW and non-consensual intimate media:** Nudity, sexually explicit content, and intimate imagery are blocked prior to provider dispatch. In production, safety gate unavailability fails closed rather than passing through.

---

## 14 Curated Core Tools (+ 79 Extended Tools = 93 Total)

The UseMo MCP server exposes **14 core tools** by default so agent context stays compact, plus **79 extended tools** discoverable on demand via `usemo_discover_tools` and callable via `usemo_run_tool` (`93` tools total, matching `https://api.usemo.com/.well-known/mcp/server-card.json`).

Start read-only, estimate cost before spending workspace credits, and poll asynchronous jobs safely:

```text
1. Check my connected UseMo workspace and how many credits I have left. (usemo_whoami)
2. Estimate the credit cost for a 2-line talking-head video and a 4-format paid social ad pack without rendering yet. (usemo_estimate_cost)
3. Generate a square studio product photo of a ceramic coffee mug on warm oak and wait for the URL. (usemo_generate_image -> usemo_get_job)
4. Discover and run extended tools like social posts, slide decks, or OpenAPI schema inspection. (usemo_discover_tools -> usemo_run_tool)
```

| Category | Core Tools (14) | Credit / state behavior |
|---|---|---|
| **Start, identity & discovery (4)** | `usemo_get_started`, `usemo_whoami`, `usemo_discover_tools`, `usemo_run_tool` | Read-only preflight + search and invoke all `79` extended tools (UGC `usemo_create_ugc_video`, Re-Cast `usemo_recast_video`, media studio `usemo_analyze_audio`, `usemo_inspect_video`, `usemo_clean_image_marks`, `usemo_edit_video`, `usemo_render_performance_clip`, `usemo_create_music_video`, music `usemo_generate_music`, SFX `usemo_generate_sfx`, 1-click video auto-score `usemo_score_video`, social posts, slide decks, GIF/meme swaps, twins, Cartoon Studio, `usemo_openapi_get`) |
| **Pricing & async jobs (2)** | `usemo_estimate_cost`, `usemo_get_job` | Read-only credit quotes (`0` cr, including Free-tier fit) and bounded job polling (`wait_sec`) |
| **Video & personalized outreach (3)** | `usemo_talking_head`, `usemo_create_video`, `usemo_create_outreach_campaign` | Asynchronous video jobs (`150` cr per started 15 s of speech or per brief; bulk sales outreach `5` cr visual pill / `25` cr spoken-name splice; `$0` on gate failure); supports `idempotency_key` and `quote_only: true` |
| **Ads & brand context (2)** | `usemo_create_ads_campaign`, `usemo_learn_context` | Multi-format ads (`25` cr/format, `100` cr 4-pack fits Free `150` cr) and `0`-credit website-to-Brand-Hub extraction |
| **Images, headshots & assets (3)** | `usemo_generate_image`, `usemo_create_profile_pic`, `usemo_list_assets` | Quality-gated product photos (`4` cr), corporate headshots (`5` cr), and read-only workspace asset listing (`asset_id` reuse) |

### Async Jobs, Idempotency & Refunds

- **Timeouts do not cancel jobs:** Paid creation tools return a `job_id` immediately. If a client or `usemo_get_job` (`wait_sec`) times out, poll `usemo_get_job` again instead of resubmitting, or call `usemo_cancel_job` (via `usemo_discover_tools`) to abort a `queued`/`processing` job and refund held credits.
- **24-hour idempotency:** Pass `idempotency_key` (MCP/SDK) or `X-Idempotency-Key` (REST) on every paid write. Reusing the same key and payload within 24 hours returns the original job without double-charging.

---

## Composable Agent Skills (`SKILL.md`)

Install all skills with one command (works with Cursor, Claude Code, Codex, Gemini CLI, OpenClaw, and the `skills` CLI), or install only the task skills your workflow uses. Delete a skill folder anytime to remove it.

```bash
npx skills add gaufire/usemo-mcp
```

### Unbranded Problem-Named Skills (`skills.sh` & ClawHub Discovery)

| Skill | Problem & Interactive MCP Apps | Published Credits |
|---|---|---|
| [`on-brand-ad-creative`](skills/on-brand-ad-creative/SKILL.md) | Generate Brand-Kit-grounded 1-to-4-format paid social ad packs and social graphics (`ui://usemo/brand-kit-picker`, `ui://usemo/batch-grid`) | `25` cr/format (`100` cr 4-pack), `2` cr social |
| [`ecommerce-product-photography`](skills/ecommerce-product-photography/SKILL.md) | Studio e-commerce product packshots and lifestyle hero stills (`ui://usemo/asset-gallery` with Remix / Upscale) | `4` cr flat (`$0` on gate failure) |
| [`ai-video-storyboard`](skills/ai-video-storyboard/SKILL.md) | Multi-shot video storyboard planning, 0-cr look/voice proof, and lip-synced presenter renders (`ui://usemo/storyboard-director`) | `0` cr proof, `120` cr draft, `+30` cr Full HD |
| [`brand-lora-assets`](skills/brand-lora-assets/SKILL.md) | Lock Brand Kits, style memory, and consented AI twins across recurring assets (`ui://usemo/brand-kit-picker`) | `0` cr Brand Kit read/learn; `5` cr headshots; `150` cr twin video |

### Top-7 Job Skills

| Skill | Job & Tools | Published Credits |
|---|---|---|
| [`usemo-talking-head-video`](skills/usemo-talking-head-video/SKILL.md) | Job 1: `usemo_talking_head` / `usemo_create_video` 1-call flow ([guide](https://usemo.com/jobs/talking-head-video)) | `150` cr per 15 s of speech (lines) or per video (brief) (`$0` failed) |
| [`usemo-ad-creatives-batch`](skills/usemo-ad-creatives-batch/SKILL.md) | Job 2: `usemo_create_ads_campaign` (1-format quickstart & 4-format pack) + `usemo_create_social_post` ([guide](https://usemo.com/jobs/ad-creatives-batch)) | `25` cr/format (`100` cr 4-pack), `2` cr social |
| [`usemo-music-sfx`](skills/usemo-music-sfx/SKILL.md) | Original music, 11-language songs & CC0 SFX ([showcase](https://usemo.com/features/music-and-sfx)) | `3` cr song / `1` cr draft or SFX (`$0` failed) |
| [`usemo-video-editing`](skills/usemo-video-editing/SKILL.md) | Audio beat analysis, video inspection + contact sheet, logo cleanup, single-pass editor & beat-synced music videos | `0` cr inspect/analyze · `2` cr edit/animatic · `3` cr clean (`$0` failed) |
| [`usemo-product-photos`](skills/usemo-product-photos/SKILL.md) | Job 3: `usemo_generate_image` quality-gated visuals ([guide](https://usemo.com/jobs/product-photos)) | `4` cr flat (`$0` failed) |
| [`usemo-ai-presenter-twin`](skills/usemo-ai-presenter-twin/SKILL.md) | Job 4: `usemo_script_to_video(twin_id)` & `usemo_render_twin` with enrollment verification ([guide](https://usemo.com/jobs/ai-presenter-digital-twin)) | `150` cr (`$0` failed) |
| [`usemo-url-to-video`](skills/usemo-url-to-video/SKILL.md) | Job 5: `usemo_learn_context` -> `usemo_create_video` ([guide](https://usemo.com/jobs/url-to-video)) | `0` cr context + `150` cr |
| [`usemo-corporate-headshots`](skills/usemo-corporate-headshots/SKILL.md) | Job 6: `usemo_create_profile_pic` corporate/LinkedIn portraits ([guide](https://usemo.com/jobs/corporate-headshots)) | `5` cr (`$0` failed) |
| [`usemo-ugc-consented-swaps`](skills/usemo-ugc-consented-swaps/SKILL.md) | Job 7: `usemo_create_ugc_video`, `usemo_recast_video`, `usemo_gif_face_swap` & `usemo_meme_face_swap` (`consent_confirmed: true`) ([guide](https://usemo.com/jobs/ugc-and-face-swap)) | UGC from `35` cr, Re-Cast from `4` cr/s, `25` cr GIF, `3` cr meme |

### General Workflow & Integration Skills

| Skill | When to use | Direct install (`~/.cursor/skills` or `~/.claude/skills`) |
|---|---|---|
| [`usemo-brand-video`](skills/usemo-brand-video/SKILL.md) | Plan, quote, render, and recover talking-head, presenter, and digital-twin videos | `mkdir -p ~/.cursor/skills/usemo-brand-video && curl -fsSL https://raw.githubusercontent.com/gaufire/usemo-mcp/main/skills/usemo-brand-video/SKILL.md -o ~/.cursor/skills/usemo-brand-video/SKILL.md` |
| [`usemo-image-and-collateral`](skills/usemo-image-and-collateral/SKILL.md) | Generate images, headshots, consented meme swaps, multi-format ads, social posts, SEO articles, and `.pptx` decks | `mkdir -p ~/.cursor/skills/usemo-image-and-collateral && curl -fsSL https://raw.githubusercontent.com/gaufire/usemo-mcp/main/skills/usemo-image-and-collateral/SKILL.md -o ~/.cursor/skills/usemo-image-and-collateral/SKILL.md` |
| [`usemo-outreach-campaigns`](skills/usemo-outreach-campaigns/SKILL.md) | Build personalized bulk B2B sales prospecting videos from one presenter master (`5` cr visual bubble / `25` cr spoken splice) | `mkdir -p ~/.cursor/skills/usemo-outreach-campaigns && curl -fsSL https://raw.githubusercontent.com/gaufire/usemo-mcp/main/skills/usemo-outreach-campaigns/SKILL.md -o ~/.cursor/skills/usemo-outreach-campaigns/SKILL.md` |
| [`usemo-api-integration`](skills/usemo-api-integration/SKILL.md) | Build server-side `@usemo.com/sdk` or HTTP integrations with `X-Idempotency-Key` and `X-UseMo-Signature` webhooks | `mkdir -p ~/.cursor/skills/usemo-api-integration && curl -fsSL https://raw.githubusercontent.com/gaufire/usemo-mcp/main/skills/usemo-api-integration/SKILL.md -o ~/.cursor/skills/usemo-api-integration/SKILL.md` |

---

## Drop-In Host Packaging (Cursor Rule & `AGENTS.md` Snippet)

- **Cursor Rule (`rules/usemo.mdc`):** Opt-in rule (`alwaysApply: false`) teaching Cursor agents UseMo's 7-job router, `usemo_whoami` -> `usemo_estimate_cost` -> `idempotency_key` -> `usemo_get_job` sequence, authorization policy, and honest "When NOT to use UseMo" boundaries. Install into any repo:

```bash
mkdir -p .cursor/rules && curl -fsSL https://raw.githubusercontent.com/gaufire/usemo-mcp/main/rules/usemo.mdc -o .cursor/rules/usemo.mdc
```

- **Drop-In `AGENTS.md` Snippet ([`templates/AGENTS.md`](templates/AGENTS.md)):** Concise copy-paste instruction block for repository `AGENTS.md` or `CLAUDE.md` files (add only after the project owner chooses UseMo; remove anytime to disable).

---

## Links & Support

- Website: [https://usemo.com](https://usemo.com)
- Job Router: [https://usemo.com/agents/start.md](https://usemo.com/agents/start.md)
- Developer & Agent Hub: [https://usemo.com/agents](https://usemo.com/agents)
- Live Quality Telemetry: [https://api.usemo.com/api/public/quality](https://api.usemo.com/api/public/quality)
- Likeness & Consent Policy: [`docs/LIKENESS-AND-CONSENT.md`](docs/LIKENESS-AND-CONSENT.md)
- Privacy Policy: [https://usemo.com/privacy](https://usemo.com/privacy)
- Terms of Service: [https://usemo.com/terms](https://usemo.com/terms)
- Support & Issues: `support@usemo.com` or [GitHub Issues](https://github.com/gaufire/usemo-mcp/issues)

## License

MIT ([`LICENSE`](LICENSE)). This repository contains public integration manifests, skills, rules, and documentation only; the hosted UseMo platform and APIs are governed by the [UseMo Terms of Service](https://usemo.com/terms).
