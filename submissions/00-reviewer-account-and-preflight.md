# Reviewer Account & Pre-Submission QA Checklist

Before submitting UseMo to Meta Muse, OpenAI ChatGPT & Codex, Anthropic Claude Directory, Google Gemini Connected Apps, or xAI Grok / Cursor Marketplace, verify every item in this checklist.

## 1. Dedicated Non-MFA Reviewer Workspace (Mandatory)

Meta Muse, OpenAI, and Anthropic run both human reviews and recurring automated synthetic login probes. SMS OTP, email magic-link challenges, CAPTCHAs on login, or Authenticator MFA will fail automated review immediately.

- [ ] **Reviewer Account Email:** `marketplace-review@usemo.com` (email + password login enabled at `https://api.usemo.com/mcp/consent` and `https://app.usemo.com/login`, **MFA/OTP disabled** for this sandbox account only).
- [ ] **Pre-Seeded Credits:** Minimum `1,000` sandbox credits (`credit_posture.ready_for_paid_renders = true`), with an automated daily top-up job so recurring Meta Muse / OpenAI probes never hit `402 Insufficient credits`.
- [ ] **Pre-Seeded Brand Kit (`ui://usemo/brand-kit-picker`):**
  - Name: `Northstar Coffee Roasters (Reviewer Demo)`
  - Colors: `#111827`, `#2563EB`, `#F59E0B`
  - Fonts: Heading `Space Grotesk`, Body `Inter`
  - Logo rules: `Top-left safe zone with 24px clear margin; high-contrast background.`
  - Tone of voice: `Direct, sensory, plain-English specialty coffee brand.`
  - Sample style adapter: `northstar-packshot-style-v1`
- [ ] **Pre-Seeded Consented Demo Presenter Twin:**
  - `twin_id`: pre-registered consented internal UseMo demo presenter (`consent_confirmed = true` documented on file) so reviewers can test `usemo_render_twin` and `usemo_talking_head` without uploading personal biometric photos.
- [ ] **Pre-Seeded Completed Assets (`ui://usemo/asset-gallery` & `ui://usemo/batch-grid`):**
  - 2 studio product photos (`1:1` and `4:5`)
  - 1 completed 2-shot talking-head pitch MP4 (`16:9`)
  - 1 completed 4-format paid social ad campaign (`instagram_square`, `stories`, `youtube`, `linkedin`)
  - 1 completed 6-slide `.pptx` launch deck

## 2. Live Protocol & Security Verification

Run the automated validator from the repository root after Wave 1 and Wave 2 deploy to production:

```bash
python3 scripts/validate.py --live
```

Confirm:
- [ ] `https://usemo.com/.well-known/poppy.json` returns HTTP `200` (`protocol_version: "1.0"`), and the official Poppy 1.0 Company Validator CLI reports **0 failed, 0 warnings**.
- [ ] `https://usemo.com` scores **Level 5 (Agent-Native)** on `https://isitagentready.com`.
- [ ] `https://api.usemo.com/mcp` and focused domain servers (`/mcp/brand`, `/mcp/video`, `/mcp/studio`, `/mcp/collateral`) answer unauthenticated MCP `2026-07-28` `server/discover` with HTTP `200`.
- [ ] Invalid Bearer tokens return HTTP `401` with `WWW-Authenticate: Bearer error="invalid_token", resource_metadata="https://api.usemo.com/.well-known/oauth-protected-resource/mcp"`.
- [ ] Missing scopes return structured `INSUFFICIENT_SCOPE` / `403` guidance linking to `https://usemo.com/auth.md`.
- [ ] All 4 SEP-1865 MCP Apps (`ui://usemo/*`) serve `text/html;profile=mcp-app` with strict CSP (`default-src 'none'`, `connect-src 'none'`) and zero unsafe HTML sinks.

## 3. Canonical Organization & Compliance URLs

Use these exact URLs across every submission console so domain ownership checks match `usemo.com`:

- **Organization Name:** `UseMo`
- **Verified Primary Domain:** `usemo.com`
- **Website / Agent Hub:** `https://usemo.com/agents`
- **Setup & Job Router:** `https://usemo.com/setup.md` and `https://usemo.com/agents/start.md`
- **Authentication Guide:** `https://usemo.com/auth.md`
- **Privacy Policy:** `https://usemo.com/privacy`
- **Terms of Service:** `https://usemo.com/terms`
- **Likeness & Consent Policy:** `https://github.com/gaufire/usemo-mcp/blob/main/docs/LIKENESS-AND-CONSENT.md`
- **Support Contact:** `support@usemo.com` (`https://usemo.com/support/agent.md`)
- **Security Contact:** `security@usemo.com`
