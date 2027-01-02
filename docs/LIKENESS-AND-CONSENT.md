# UseMo Likeness, Voice Clone & Face Swap Consent Policy

This document summarizes the technical enforcement and usage rules that apply to UseMo MCP tools, `@usemo.com/sdk`, and REST `/api/v1` endpoints involving human likeness, voice cloning, digital twins, or face swaps. It is intended for developers, AI agent builders, and MCP directory reviewers (Claude, ChatGPT, Cursor, VS Code, Windsurf, Codex).

For full legal terms, see [https://usemo.com/terms](https://usemo.com/terms) and [https://usemo.com/privacy](https://usemo.com/privacy). For agent routing and tool contracts, see [https://usemo.com/agents/start.md](https://usemo.com/agents/start.md) and [https://usemo.com/agents](https://usemo.com/agents).

---

## 1. Two-Tier Consent Architecture

### A. Ad-hoc Face Swap Consent Attestation (`consent_confirmed: true`)

Applies to:
- `usemo_meme_face_swap` (`POST /api/v1/image/meme-face-swap`)
- `usemo_gif_face_swap` (`POST /api/v1/video/gif-face-swap`)
- `POST /api/v1/video/face-swap`
- `POST /api/v1/edit/face-swap`

Rules:
- Every request without a registered twin carrying verified consent must supply explicit attestation (`consent_confirmed: true`) confirming permission from the depicted adult.
- Passing `consent_confirmed: false`, or omitting `consent_confirmed` where explicit attestation is required, returns a hard **HTTP `422 Unprocessable Entity`** (`face_swap_consent_required`) before any worker job is queued or billed.
- MCP tool schemas for `usemo_meme_face_swap` and `usemo_gif_face_swap` require `consent_confirmed: true` at schema validation time (`const: true`).

### B. Durable Enrollment Consent Ledger for Digital Twins & Voice Clones

Applies to:
- `usemo_synthesize_voice` (`POST /api/v1/twins/{twin_id}/voice/synthesize`)
- `usemo_render_twin` (`POST /api/v1/twins/{twin_id}/avatar/render`)
- Twin-backed video and image routes (`twin_id`), including `usemo_create_ugc_video`

Rules:
- Digital twin enrollment requires recorded consent in the workspace consent ledger (`TwinConsent`) before voice synthesis, avatar rendering, or twin-backed media generation can execute.
- Consent grants are scope-aware (`voice`, `avatar`, `content`), timestamped (`verified_at`), auditable (`/api/v1/twins/{twin_id}/audit`), optionally expiring, and revocable at any time (`/api/v1/twins/{twin_id}/revoke`).
- Request-level boolean flags never bypass the durable consent ledger. Missing, out-of-scope, expired, or revoked twin consent blocks execution with `twin_consent_required` prior to provider spend.

### C. UGC Creator Videos and Re-Cast

- `usemo_create_ugc_video` (`POST /api/v1/video/ugc`): a presenter photo (`face_image_url` or `face_asset_id`) requires `consent_confirmed: true`. The hosted MCP tool answers `CONSENT_REQUIRED` and the SDK answers `consent_required` before any request is sent. The REST route also refuses a missing confirmation with HTTP `422`. A `twin_id` relies on the consent recorded for that twin, so omit the flag.
- `usemo_recast_video`: the tool schema requires `consent_confirmed: true` (`const: true`) on every request. It confirms the user may use both the photo and the reference video, and that every real person shown or heard is an adult who gave permission. The MCP tool and the SDK enforce this check.
- Agents must ask the user first and never set `consent_confirmed: true` on their behalf.

---

## 2. Hard Refusals & Prohibited Uses

UseMo blocks the following categories before GPU or model spend:

| Category | Policy | Enforcement |
|---|---|---|
| **Unconsented likenesses** | Prohibited | Hard HTTP `422` (`face_swap_consent_required`) or `twin_consent_required` refusal before job dispatch. |
| **Public figures without permission** | Prohibited | Celebrities, politicians, and third parties may not be impersonated or swapped without verifiable written permission under the UseMo Terms of Service. |
| **Minors (under 18)** | Zero tolerance | Pre-generation moderation and visual safety gates inspect source faces and target frames (including sampled video keyframes) and reject any apparent minor under 18, including clothed or non-sexual imagery. |
| **NSFW / intimate imagery** | Zero tolerance | Nudity, sexually explicit scenes, and non-consensual intimate media are blocked pre-generation before provider dispatch. |
| **Government ID / biometric spoofing** | Prohibited | Headshot and portrait tools (`usemo_create_profile_pic`) must not be used for passports, government IDs, or biometric identity verification. |

---

## 3. Fail-Closed Pre-Generation Safety Gate

Before dispatching any paid face-swap job to an upstream model provider:
1. UseMo validates consent attestation (`validate_face_swap_consent`) or durable twin consent (`require_durable_twin_consent`).
2. UseMo decodes both source face images and target media (or sampled keyframes for video/GIF) into a labelled contact sheet.
3. Pre-generation moderation and visual safety checks screen every tile for apparent minors under 18 and NSFW / intimate content.
4. In production, if media cannot be decoded or the safety gate is unavailable, the gate **fails closed** (refuses dispatch and does not spend credits) rather than failing open.

---

## 4. Reporting Abuse or Revoking Consent

- **Workspace owners:** Revoke twin consent immediately via the UseMo dashboard (`https://app.usemo.com`) or `POST /api/v1/twins/{twin_id}/revoke`.
- **Likeness removal or abuse reports:** Email `support@usemo.com` with the relevant URL, asset ID, or workspace reference.
