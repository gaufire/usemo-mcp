---
name: ai-video-storyboard
description: Plan, quote, preview, and render multi-shot talking-head and brand videos from a brief, script, or URL via MCP, CLI, or REST API. Use when building structured shot-by-shot storyboards with 0-credit look-and-voice proof, 120-credit 480p drafts, and +30-credit Full HD finalization; do not use for frame-accurate NLE timeline editing of user-shot footage or realtime live streaming.
---

# AI Video Storyboard & Multi-Shot Presenter Production

Turn a product brief, script, or public webpage into a grounded multi-shot storyboard, inspect shots in `ui://usemo/storyboard-director`, and render lip-synced presenter or brand videos with draft-first cost control (`https://api.usemo.com/mcp` or `https://api.usemo.com/mcp/video`).

Canonical references:
- Job guides: `https://usemo.com/jobs/talking-head-video` and `https://usemo.com/jobs/url-to-video`
- Agent Job Router: `https://usemo.com/agents/start.md`
- Interactive MCP App: `ui://usemo/storyboard-director` (shot keyframes, camera/motion prompts, spoken lines, QC status badges, and per-shot Regenerate controls)

## 1. Draft-First Storyboard Workflow

1. **Preflight identity and credit posture (`0` credits, read-only):**
   Call `usemo_whoami` (`GET /api/v1/whoami`) to confirm workspace limits (`max_video_length_sec`, `concurrent_jobs`) and `credit_posture.credits_remaining`.
2. **Ground in Brand Hub context (`0` credits):**
   Call `usemo_get_brand_context` (or `usemo_learn_context` on a public URL) so product claims, ICP, and tone ground the storyboard before any GPU render runs.
3. **Plan and quote before rendering (`0` credits):**
   - Use `usemo_discover_tools` (`query: "storyboard"`) to access `usemo_plan_video` and `usemo_quote_cost`, or call `usemo_estimate_cost` / `POST /api/v1/video/talking-head/quote` for multi-line presenter scenes.
   - Review spoken lines so each ~8-second shot carries one natural sentence, and present the exact credit tiers to the user before spending credits:
     - Presenter look-and-voice proof (`mode: "proof"`): `0` credits.
     - 480p storyboarded draft (`usemo_create_video` draft): `60` credits per started 15 seconds where draft mode is enabled (`usemo_create_video` needs the Creator plan or higher).
     - Full HD 1080p upgrade after draft approval: `+15` credits (`75` credits total).
4. **Render, inspect in Storyboard Director, and poll bounded:**
   - Submit with a unique `idempotency_key` (`usemo_create_video`, `usemo_talking_head`, or `usemo_script_to_video`).
   - Poll `usemo_get_job` (`GET /api/v1/jobs/{job_id}`) until terminal status. Every clip runs through lip-sync, identity, and visual coherence gates; failed renders refund automatically at `$0`.

## 2. Likeness & Voice Consent Rule

- Only pass a custom `face_image_url`, `voice_sample_url`, or `twin_id` when the user owns the rights or has explicit documented permission from the depicted adult (`consent_confirmed=true`). Never impersonate unconsented third parties or public figures.

## 3. When NOT to Use This Skill

- **Frame-accurate NLE editing, color grading, or trimming existing raw camera footage:** UseMo generates new AI shots and stitches gated scenes rather than replacing Premiere, DaVinci Resolve, or Final Cut.
- **Sub-second interactive live video calls or WebRTC streaming:** Renders are asynchronous queued jobs.
- **Local-only video compression or subtitle burning without cloud upload:** Route to `https://usemo.com/tools/video-compressor` or `https://usemo.com/tools/subtitle-fixer`.
