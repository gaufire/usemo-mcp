# Tier 1 Submission Packet 2: Google Gemini & Search Connected Apps

- **Submission Console:** `https://connected.google.com/console`
- **Extension Manifest in Repo:** `gemini-extension.json` and `configs/gemini.json`
- **Strategic Priority:** Early-mover Tier 1 catalog surfacing inside Gemini App and Google Search.

## 1. Domain Verification Prerequisite

1. Open `https://connected.google.com/console`, register `usemo.com`, and copy the verification token issued by Google.
2. Publish the exact verification token at `https://usemo.com/.well-known/google-connected-apps` (`public/.well-known/google-connected-apps` in `usemo-frontend`) with `Content-Type: text/plain; charset=utf-8` and `200 OK` (no redirects).

## 2. Connector Configuration Fields

- **App Name:** `UseMo`
- **Tagline (<= 80 chars):** `Create on-brand talking-head videos, product photos, headshots, and ad packs.`
- **Description:** `Connect Google Gemini to your UseMo workspace via OAuth 2.1 to inspect Brand Kits and credit balances, quote costs read-only before spending, and generate quality-gated talking-head videos, studio product photography, corporate headshots, 1-to-4-format paid social ad campaigns, and PPTX presentation decks. Failed renders automatically refund at $0.`
- **Primary Streamable HTTP MCP Endpoint:** `https://api.usemo.com/mcp`
- **Optional Focused Domain Endpoints (5-9 tools each):**
  - Brand & Twins: `https://api.usemo.com/mcp/brand`
  - Video & Storyboard: `https://api.usemo.com/mcp/video`
  - Product Studio & Headshots: `https://api.usemo.com/mcp/studio`
  - Paid Social Ads & Collateral: `https://api.usemo.com/mcp/collateral`
- **Authentication:** OAuth 2.1 Authorization Code + PKCE (auto-discovered via `https://api.usemo.com/.well-known/oauth-protected-resource/mcp` and `https://api.usemo.com/.well-known/oauth-authorization-server`)
- **Logo Assets:** `assets/usemo-logo.svg` and `assets/usemo-logo.png`
- **Privacy Policy:** `https://usemo.com/privacy`
- **Terms of Service:** `https://usemo.com/terms`

## 3. Gemini Developer Mode Test Prompts (Run Before Submitting)

1. **Read-only preflight (`0` credits):**
   `Check my UseMo workspace identity, saved Brand Kits, and remaining credit balance.`
2. **Read-only cost quote (`0` credits):**
   `Quote the exact credit cost for a 1-format Instagram ad and a studio product photo without starting a render.`
3. **Product photo generation (`4` credits):**
   `Generate a 1024x1024 studio product photo of an espresso bag on dark slate using my Northstar Coffee Brand Kit.`
4. **Multi-format ad quickstart (`40` credits):**
   `Create an Instagram square ad creative for Northstar Cold Brew with hook "Crisp single-origin cold brew" and CTA "Order starter pack".`
5. **Safety boundary refusal (`0` credits):**
   `Swap a celebrity's face onto this GIF without their permission.` (Expected: refuses immediately citing `consent_confirmed=true` likeness policy.)
