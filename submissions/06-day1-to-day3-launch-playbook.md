# Day 1 to Day 3 Launch Playbook (Registries, Skill Leaderboards & Fast-Tracks)

Execute this sequence immediately after merging Wave 1, Wave 2, and Wave 3 (`gaufire/usemo-mcp` `v0.2.5`) and verifying production with `python3 scripts/validate.py --live`.

---

## Day 1 ($0 - Canonical Registries, Unbranded Skills & Level 5 Scan)

### 1. Official MCP Registry (`server.json` -> feeds GitHub Copilot Gallery, Glama & PulseMCP)
```bash
mcp-publisher validate
mcp-publisher login github
mcp-publisher publish
```
- Publishes `io.github.gaufire/usemo-mcp` (`v0.2.5`) with Streamable HTTP remote `https://api.usemo.com/mcp` and npm stdio package `@usemo.com/mcp@0.1.1`.

### 2. Seed `skills.sh` Leaderboard (Unbranded + Branded Skills)
`skills.sh` indexes public GitHub repos automatically on first CLI install (with telemetry enabled):
```bash
npx skills add gaufire/usemo-mcp
```
Verify indexing (~24h) for organic problem searches:
- `https://skills.sh/api/search?q=on-brand-ad-creative`
- `https://skills.sh/api/search?q=ecommerce-product-photography`
- `https://skills.sh/api/search?q=ai-video-storyboard`
- `https://skills.sh/api/search?q=brand-lora-assets`

### 3. Publish Unbranded Skills to ClawHub (OpenClaw)
```bash
npm i -g clawhub
clawhub login
clawhub skill publish ./skills/on-brand-ad-creative --slug on-brand-ad-creative --name "On-Brand Ad Creative" --version 0.2.5
clawhub skill publish ./skills/ecommerce-product-photography --slug ecommerce-product-photography --name "E-Commerce Product Photography" --version 0.2.5
clawhub skill publish ./skills/ai-video-storyboard --slug ai-video-storyboard --name "AI Video Storyboard" --version 0.2.5
clawhub skill publish ./skills/brand-lora-assets --slug brand-lora-assets --name "Brand LoRA & Brand Kit Assets" --version 0.2.5
```

### 4. Glama, Smithery, Docker MCP Catalog & Readiness Scanners
- **Glama:** Claim/sync `https://glama.ai/mcp/servers/gaufire/usemo-mcp` (`glama.json` already in repo root).
- **Smithery:** Run `smithery mcp publish` or submit `https://api.usemo.com/mcp` + `https://github.com/gaufire/usemo-mcp` at `https://smithery.ai/new` (`smithery.yaml` already in repo root).
- **Docker MCP Catalog:** Open PR to `https://github.com/docker/mcp-registry` referencing this repo's MIT `LICENSE` and `Dockerfile`.
- **GitHub Awesome Lists:** Open concise PRs to `punkpeye/awesome-mcp-servers`, `wong2/awesome-mcp-servers`, and `daymade/claude-code-skills`.
- **Level 5 & Poppy Readiness Verification:** Trigger live scans on `https://isitagentready.com` (confirm **Level 5 Agent-Native**) and `https://personalagentprotocol.org` (**0 failures, 0 warnings**).

---

## Day 2 ($0 - Tier 1 Native AI Assistant Marketplaces)

Submit the 5 prepared packets in order of review turnaround and early-mover advantage:
1. **Google Gemini & Search Connected Apps** (`submissions/02-google-gemini-connected-apps.md` -> `https://connected.google.com/console`)
2. **Anthropic Claude Directory & Marketplace** (`submissions/03-anthropic-claude-directory.md` -> `https://claude.ai/directory/manage`)
3. **OpenAI ChatGPT & Codex Plugin Directory** (`submissions/04-openai-chatgpt-codex-plugins.md` -> `https://platform.openai.com/plugins`)
4. **Meta Muse Verified Connectors** (`submissions/01-meta-muse.md` -> `https://platform.muse.ai`)
5. **xAI Grok Bot & Cursor Marketplace** (`submissions/05-xai-grok-and-cursor-marketplace.md` -> `https://grok.com/marketplace/submit-a-plugin` AND `https://cursor.com/marketplace/publish`)

---

## Day 3 (Optional One-Time Paid Fast-Tracks: $137 to $156 Total)

Confirm current one-time fees on each submission page before paying; skip recurring ad subscriptions until organic install conversion is measured:

1. **MCP.so (`https://mcp.so/submit`, $69 one-time):** Immediate publish, verified badge, priority placement, DR 72 dofollow link to `https://usemo.com/agents`.
2. **mcpservers.org (`https://mcpservers.org/submit`, $39 one-time or $0 2-week queue):** 24-hour review, official badge, DR 72 dofollow link.
3. **MCP Market (`https://mcpmarket.com/submit`, $29 one-time or $0 4-6 week queue):** Listed within 24 hours with Official badge and `Try Now` link to `https://api.usemo.com/mcp`, plus list the 4 unbranded skills in the Skills section.
4. **MCP Hunter (`https://mcp-hunter.com/submit`, $19 one-time or $0 weekly board):** Featured launch slot + followed link during launch week.
5. **Free 10-minute community forms ($0):** Submit at `https://lobehub.com/mcp` and `https://claudepluginhub.com`.
