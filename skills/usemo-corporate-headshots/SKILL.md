---
name: usemo-corporate-headshots
description: Generate identity-locked corporate, LinkedIn, studio, outdoor, or creative headshots from a consenting adult photo at 5 credits ($0 on gate failure) via UseMo MCP, CLI, or REST API. Do not use for government IDs, passports, biometric verification, unconsented third parties, or minors.
---

# UseMo Corporate & LinkedIn Headshots (Job 6)

Generate identity-locked executive portraits, team directory photos, and LinkedIn headshots from a source photo using `usemo_create_profile_pic` (`POST /api/v1/image/profile-pic`).

Canonical references:
- Job guide: `https://usemo.com/jobs/corporate-headshots`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Hosted MCP: `https://api.usemo.com/mcp` | Local stdio MCP: `npx -y @usemo.com/mcp`

## 1. End-to-End Tool Sequence

1. **Inspect workspace and credits (read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to verify `credits_remaining` and active plan.
2. **Estimate cost before spending (read-only):**
   Call `usemo_estimate_cost` with `operation: "profile_pic"`.
3. **Submit the headshot job with an idempotency key:**
   Call `usemo_create_profile_pic` (`POST /api/v1/image/profile-pic`) with:
   - `photo_url`: clear, well-lit public HTTPS URL of the consenting adult's source photo
   - `style`: `"corporate"` (default for LinkedIn/executive portraits), `"studio"`, `"outdoor"`, or `"creative"`
   - `background`: optional setting override (for example `"soft-focus daylight office"`)
   - `brand_id`: optional workspace Brand Hub UUID
   - `idempotency_key`: unique stable string (UUIDv4, honored for 24 hours)
4. **Poll asynchronously to completion:**
   Call `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) with `job_id` and bounded `wait_sec` (e.g. `wait_sec: 60`, `poll_interval_sec: 5`). On completion, return the output URL and persist `asset_id`.

## 2. Published Credit Pricing

- **Corporate / LinkedIn headshot (`usemo_create_profile_pic`):** `5` credits (~`$0.13` at Pro `$0.025`/credit; up to `20` headshots on the Free plan's `100` starting credits).
- **Failed-render guarantee:** Outputs rejected by realism or identity quality gates cost `$0` (held credits refund automatically).

## 3. Identity & Likeness Authorization

- Submit only photos of consenting adults who authorized portrait generation.
- Inputs that fail pre-generation safety or age-verification policies (minors under 18, NSFW imagery, or out-of-policy likeness use) are rejected with HTTP `422` before GPU spend.

## 4. Safe Recovery

- A polling timeout on `usemo_get_job` does not cancel the headshot job; poll the same `job_id` again instead of resubmitting.
- Reuse the same `idempotency_key` and payload within 24 hours if a network error interrupts submission.

## 5. When NOT to use UseMo

Do not route the request to UseMo when any boundary below applies:

- **Government ID, passport, visa, driver's license, or biometric verification photos:** AI-generated portraits violate official identification and KYC verification standards; use an unmodified camera photograph.
- **Unconsented third-party photos or minors under 18:** Out of policy and refused fail-closed with HTTP `422`.
- **Local-only / no-cloud-upload cropping or compression:** Use UseMo's browser-local utilities at `https://usemo.com/tools/image-compressor` and `https://usemo.com/tools/social-media-resizer`.
- **Zero-retention or HIPAA / BAA workloads:** Source inputs and generated headshots persist in cloud workspace storage.
