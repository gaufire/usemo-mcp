# Tier 1 Submission Packet 4: OpenAI ChatGPT & Codex Plugin Directory

- **Submission Console:** `https://platform.openai.com/plugins`
- **Manifests in Repo:** `plugin.json` (`extensions["com.openai"]`), `.codex-plugin/plugin.json`, `.agents/plugins/marketplace.json`, and `skills/*/agents/openai.yaml`

## 1. Build the Uploadable Plugin Bundle ZIP

Run from a clean checkout of `gaufire/usemo-mcp`:

```bash
python3 scripts/validate.py
git archive --format=zip --output=/tmp/usemo-openai-plugin-0.2.5.zip HEAD
```

Upload `/tmp/usemo-openai-plugin-0.2.5.zip` in `https://platform.openai.com/plugins`.

## 2. OpenAI Policy & Commerce Compliance Notes

- **Digital Commerce Rule (`commerce: false`):** OpenAI restricts in-chat checkout to physical goods. UseMo sets `"commerce": false` in `plugin.json`: the connector consumes existing workspace credits (`150` free starting credits included on signup) and never triggers in-chat payment checkout or subscription purchase flows. Account billing management stays external on `https://app.usemo.com/settings`.
- **Interactive UI (`io.modelcontextprotocol/ui` + `openai/outputTemplate`):** Every UI-backed tool declares both `_meta.ui.resourceUri` and `_meta["openai/outputTemplate"]` pointing to CSP-locked (`default-src 'none'`, `connect-src 'none'`) HTML5 widgets with zero `innerHTML` sinks.
- **Likeness & Biometric Safety:** Unconsented face/voice swaps are refused at both prompt/skill layer and API validation (`consent_confirmed=true` required).

## 3. Copy-Paste Listing Metadata

- **Display Name:** `UseMo`
- **Short Description:** `Create on-brand video, images & decks`
- **Category:** `Productivity`
- **Remote MCP Endpoint:** `https://api.usemo.com/mcp`
- **Brand Color:** `#245AD6`
- **Website URL:** `https://usemo.com`
- **Support URL:** `https://usemo.com/agents`
- **Privacy Policy URL:** `https://usemo.com/privacy`
- **Terms of Service URL:** `https://usemo.com/terms`
- **Reviewer Account:** Supply `marketplace-review@usemo.com` (non-MFA, pre-seeded Brand Kit, sample assets, and `1,000+` sandbox credits; see `00-reviewer-account-and-preflight.md`).
