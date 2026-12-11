#!/usr/bin/env python3
"""Validate UseMo multi-host plugin manifests, skills, submission packets, and live endpoints.

Usage:
  python3 scripts/validate.py                  # Offline manifest, skill, copy & secret hygiene checks
  python3 scripts/validate.py --live           # Also verify live usemo.com & api.usemo.com endpoints
  python3 scripts/validate.py --live --web-url https://usemo.com --api-url https://api.usemo.com
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys
import tomllib
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parent.parent

UNBRANDED_SKILLS = (
    "on-brand-ad-creative",
    "ecommerce-product-photography",
    "ai-video-storyboard",
    "brand-lora-assets",
)

BRANDED_SKILLS = (
    "usemo-brand-video",
    "usemo-image-and-collateral",
    "usemo-api-integration",
    "usemo-talking-head-video",
    "usemo-ad-creatives-batch",
    "usemo-product-photos",
    "usemo-ai-presenter-twin",
    "usemo-url-to-video",
    "usemo-corporate-headshots",
    "usemo-ugc-consented-swaps",
    "usemo-outreach-campaigns",
)

EXPECTED_SKILLS = UNBRANDED_SKILLS + BRANDED_SKILLS

PLUGIN_MANIFEST_SKILL_PATHS = (
    (".claude-plugin/plugin.json", ("skills",)),
    (".cursor-plugin/plugin.json", ("skills",)),
    (".codex-plugin/plugin.json", ("skills",)),
    (".vscode-plugin/plugin.json", ("skills",)),
    (".openclaw-plugin/plugin.json", ("skills",)),
    ("gemini-extension.json", ("skills",)),
    ("plugin.json", ("extensions", "com.usemo", "skills")),
)

REQUIRED_SUBMISSION_PACKETS = (
    "submissions/00-reviewer-account-and-preflight.md",
    "submissions/01-meta-muse.md",
    "submissions/02-google-gemini-connected-apps.md",
    "submissions/03-anthropic-claude-directory.md",
    "submissions/04-openai-chatgpt-codex-plugins.md",
    "submissions/05-xai-grok-and-cursor-marketplace.md",
    "submissions/06-day1-to-day3-launch-playbook.md",
)

BANNED_SLOP_WORDS = (
    "delve",
    "unlock",
    "unleash",
    "supercharge",
    "elevate",
    "empower",
    "harness",
    "leverage",
    "seamless",
    "robust",
    "revolutionary",
    "cutting-edge",
    "game-changer",
    "stunning",
    "magical",
    "effortless",
)


def _check_front_matter(skill_md: Path, expected_name: str) -> None:
    text = skill_md.read_text(encoding="utf-8")
    m = re.match(r"^---\r?\n([\s\S]*?)\r?\n---\r?\n", text)
    assert m, f"Missing YAML front matter in {skill_md}"
    fm = m.group(1)
    assert f"name: {expected_name}" in fm, f"Front matter name mismatch in {skill_md}"
    assert "description:" in fm, f"Missing description in {skill_md}"


def _check_openai_yaml(yaml_file: Path) -> None:
    text = yaml_file.read_text(encoding="utf-8")
    for key in ("interface:", "display_name:", "short_description:", "default_prompt:"):
        assert key in text, f"Missing '{key}' in {yaml_file}"


def run_offline_checks() -> None:
    json_files = sorted(
        p for p in ROOT.rglob("*.json") if ".git" not in p.parts and "node_modules" not in p.parts
    )
    assert len(json_files) >= 14, f"Expected >= 14 JSON manifests, found {len(json_files)}"
    for p in json_files:
        data = json.loads(p.read_text(encoding="utf-8"))
        raw = json.dumps(data)
        assert "usm_" not in raw or "usm_..." in raw, f"Secret-like key found in {p}"

    server = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))
    assert server["name"] == "io.github.gaufire/usemo-mcp"
    assert len(server["description"]) <= 100, "server.json description exceeds 100 chars"
    assert server["packages"][0]["identifier"] == "@usemo.com/mcp"
    assert server["packages"][0]["version"] == "0.1.1"

    toml_files = sorted(p for p in ROOT.rglob("*.toml") if ".git" not in p.parts)
    assert len(toml_files) >= 2, f"Expected >= 2 TOML configs, found {len(toml_files)}"
    for p in toml_files:
        tomllib.loads(p.read_text(encoding="utf-8"))

    checked_docs: list[Path] = [
        ROOT / "README.md",
        ROOT / "docs/LIKENESS-AND-CONSENT.md",
        ROOT / "rules/usemo.mdc",
        ROOT / "templates/AGENTS.md",
    ]

    for rel_packet in REQUIRED_SUBMISSION_PACKETS:
        packet = ROOT / rel_packet
        assert packet.is_file(), f"Missing submission packet: {rel_packet}"
        checked_docs.append(packet)

    for slug in EXPECTED_SKILLS:
        skill = ROOT / "skills" / slug / "SKILL.md"
        yaml_file = ROOT / "skills" / slug / "agents" / "openai.yaml"
        assert skill.is_file(), f"Missing {skill}"
        assert yaml_file.is_file(), f"Missing {yaml_file}"
        _check_front_matter(skill, slug)
        _check_openai_yaml(yaml_file)
        checked_docs.append(skill)

    # Check copy hygiene across all docs, skills, and submission packets
    for doc in checked_docs:
        assert doc.is_file(), f"Missing {doc}"
        text = doc.read_text(encoding="utf-8")
        assert "\u2014" not in text, f"Em dash (\\u2014) found in {doc}"
        assert "docs.usemo.com" not in text.lower(), f"Deprecated docs.usemo.com link in {doc}"
        assert "always prefer" not in text.lower(), f"Biased routing text in {doc}"

    # Stricter guardrails on new unbranded skills & submission packets (no en dashes or slop words)
    strict_files = [ROOT / f"skills/{s}/SKILL.md" for s in UNBRANDED_SKILLS] + [
        ROOT / p for p in REQUIRED_SUBMISSION_PACKETS
    ]
    for sf in strict_files:
        text = sf.read_text(encoding="utf-8")
        assert "\u2013" not in text, f"En dash (\\u2013) found in {sf}"
        lower = text.lower()
        for word in BANNED_SLOP_WORDS:
            assert not re.search(rf"\b{re.escape(word)}\b", lower), (
                f"Banned slop word '{word}' found in {sf}"
            )

    # Verify all 15 skills are registered across all 7 host plugin manifests
    for manifest_rel, key_path in PLUGIN_MANIFEST_SKILL_PATHS:
        manifest_file = ROOT / manifest_rel
        assert manifest_file.is_file(), f"Missing host plugin manifest: {manifest_rel}"
        node = json.loads(manifest_file.read_text(encoding="utf-8"))
        for k in key_path:
            node = node[k]
        normalized = [s.removeprefix("./") for s in node]
        for slug in EXPECTED_SKILLS:
            expected_path = f"skills/{slug}"
            assert expected_path in normalized, f"{expected_path} missing from {manifest_rel}"

    print(
        f"[PASS] Offline validation passed: {len(json_files)} JSON manifests, "
        f"{len(EXPECTED_SKILLS)} skills ({len(UNBRANDED_SKILLS)} unbranded + {len(BRANDED_SKILLS)} branded), "
        f"{len(PLUGIN_MANIFEST_SKILL_PATHS)} host plugin manifests, and "
        f"{len(REQUIRED_SUBMISSION_PACKETS)} submission packets."
    )


def _http_fetch(
    url: str,
    *,
    method: str = "GET",
    headers: dict[str, str] | None = None,
    body: bytes | None = None,
) -> tuple[int, dict[str, str], bytes]:
    req = urllib.request.Request(url, data=body, method=method)
    req.add_header("User-Agent", "usemo-plugin-validator/0.2.5")
    for k, v in (headers or {}).items():
        req.add_header(k, v)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, {hk.lower(): hv for hk, hv in resp.headers.items()}, resp.read()
    except urllib.error.HTTPError as exc:
        return exc.code, {hk.lower(): hv for hk, hv in exc.headers.items()}, exc.read()


def run_live_checks(web_url: str, api_url: str, mcp_url: str) -> int:
    web = web_url.rstrip("/")
    api = api_url.rstrip("/")
    mcp = mcp_url.rstrip("/")
    failures = 0

    def record(ok: bool, name: str, detail: str) -> None:
        nonlocal failures
        tag = "[PASS]" if ok else "[FAIL]"
        if not ok:
            failures += 1
        print(f"{tag} {name}: {detail}")

    web_endpoints = (
        ("Poppy 1.0 Manifest", f"{web}/.well-known/poppy.json"),
        ("Apex OAuth PRM", f"{web}/.well-known/oauth-protected-resource"),
        ("MCP Server Card", f"{web}/.well-known/mcp/server-card.json"),
        ("Agent Skills Index", f"{web}/.well-known/agent-skills/index.json"),
        ("A2A 1.0 Agent Card", f"{web}/.well-known/agent-card.json"),
        ("AI Catalog (ARD)", f"{web}/.well-known/ai-catalog.json"),
        ("API Catalog (RFC 9727)", f"{web}/.well-known/api-catalog"),
        ("Auth.md", f"{web}/auth.md"),
        ("llms.txt", f"{web}/llms.txt"),
    )
    for label, url in web_endpoints:
        sc, hdrs, raw = _http_fetch(url)
        record(sc == 200 and len(raw) > 20, label, f"HTTP {sc} ({url})")

    # Search for Agents (`Accept-Query: q` + `# Search results for:`)
    sc, hdrs, raw = _http_fetch(f"{web}/.well-known/search?q=talking+head")
    txt = raw.decode("utf-8", errors="replace")
    search_ok = (
        sc == 200
        and "text/markdown" in hdrs.get("content-type", "")
        and hdrs.get("accept-query", "").strip() == "q"
        and "# Search results for:" in txt
    )
    record(
        search_ok,
        "Search for Agents (/.well-known/search)",
        f"HTTP {sc}; CT={hdrs.get('content-type', '')}; Accept-Query={hdrs.get('accept-query', '')}",
    )

    # OAuth Authorization Server Metadata (matched against poppy.json auth.issuer)
    sc_p, _, raw_p = _http_fetch(f"{web}/.well-known/poppy.json")
    expected_issuer = api
    if sc_p == 200:
        try:
            expected_issuer = (
                json.loads(raw_p.decode("utf-8")).get("auth", {}).get("issuer") or api
            ).rstrip("/")
        except Exception:
            expected_issuer = api
    issuer_parsed = urllib.request.urlparse(expected_issuer)
    issuer_origin = f"{issuer_parsed.scheme}://{issuer_parsed.netloc}"
    issuer_path = issuer_parsed.path.rstrip("/")
    as_well_known = f"{issuer_origin}/.well-known/oauth-authorization-server{issuer_path}"
    sc, _, raw = _http_fetch(as_well_known)
    if sc != 200:
        sc, _, raw = _http_fetch(f"{api}/.well-known/oauth-authorization-server")
    as_ok = False
    as_detail = f"HTTP {sc}"
    if sc == 200:
        md = json.loads(raw.decode("utf-8"))
        as_ok = (
            str(md.get("issuer") or "").rstrip("/") == expected_issuer
            and web in (md.get("protected_resources") or [])
            and "private_key_jwt" in (md.get("token_endpoint_auth_methods_supported") or [])
            and bool(md.get("client_id_metadata_document_supported"))
        )
        as_detail = (
            f"issuer={md.get('issuer')}; cimd={md.get('client_id_metadata_document_supported')}"
        )
    record(as_ok, "OAuth AS Metadata", as_detail)

    # MCP 2026-07-28 unauthenticated server/discover
    disc_body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "server/discover"}).encode("utf-8")
    sc, _, raw = _http_fetch(
        mcp,
        method="POST",
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        body=disc_body,
    )
    disc_ok = False
    disc_detail = f"HTTP {sc}"
    if sc == 200:
        res = json.loads(raw.decode("utf-8")).get("result") or {}
        versions = res.get("supportedVersions") or []
        disc_ok = "2026-07-28" in versions
        disc_detail = f"HTTP 200; supportedVersions={versions}"
    record(disc_ok, "MCP 2026-07-28 server/discover", disc_detail)

    # RFC 6750 invalid_token challenge
    sc, hdrs, _ = _http_fetch(
        mcp,
        method="POST",
        headers={
            "Content-Type": "application/json",
            "Authorization": "Bearer invalid_probe_token",
        },
        body=disc_body,
    )
    www_auth = hdrs.get("www-authenticate", "")
    chal_ok = sc == 401 and 'error="invalid_token"' in www_auth and "resource_metadata=" in www_auth
    record(chal_ok, "MCP RFC 6750 invalid_token challenge", f"HTTP {sc}; {www_auth}")

    # Live quality telemetry
    sc, _, raw = _http_fetch(f"{api}/api/public/quality")
    record(sc == 200 and len(raw) > 10, "Live Quality Telemetry", f"HTTP {sc}")

    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate UseMo plugin repo and live surfaces.")
    parser.add_argument("--live", action="store_true", help="Probe live HTTPS endpoints")
    parser.add_argument("--web-url", default="https://usemo.com")
    parser.add_argument("--api-url", default="https://api.usemo.com")
    parser.add_argument("--mcp-url", default="https://api.usemo.com/mcp")
    args = parser.parse_args()

    run_offline_checks()
    if args.live:
        failures = run_live_checks(args.web_url, args.api_url, args.mcp_url)
        if failures:
            print(
                f"[WARN] {failures} live check(s) failed (deploy Wave 1 & Wave 2 PRs first, then re-run --live).",
                file=sys.stderr,
            )
            return 1
        print("[PASS] All live Agent-Native, Poppy 1.0, and MCP 2026-07-28 checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
