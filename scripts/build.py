#!/usr/bin/env python3
"""Validate every package in this repo against the directories' limits and build the upload files.

    python scripts/build.py            # validate, then build dist/ (a draft ZIP if placeholders remain)
    python scripts/build.py --live     # also check the live server: tools, titles, annotations, schemas, version
    python scripts/build.py --release  # fail instead of building a draft when placeholders remain

Standard library only (plus Pillow for image checks, skipped with a warning if missing).
"""
import json
import pathlib
import re
import sys
import urllib.request
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
URL = "https://jobzeta.com/api/mcp"
errors: list[str] = []
warnings: list[str] = []


def load(path: str):
    try:
        return json.loads((ROOT / path).read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        errors.append(f"{path}: {exc}")
        return {}


def limit(label: str, value, most: int, least: int = 1):
    size = len(value) if value is not None else 0
    if not least <= size <= most:
        errors.append(f"{label}: {size} characters, must be {least}-{most}")


def https(label: str, value):
    if not isinstance(value, str) or not value.startswith("https://") or len(value) > 1024:
        errors.append(f"{label}: must be an https URL of at most 1,024 characters")


def square_image(path: pathlib.Path, least: int, most: int):
    try:
        from PIL import Image
    except ImportError:
        warnings.append("Pillow not installed: image sizes not checked")
        return
    if not path.exists():
        errors.append(f"{path.relative_to(ROOT)}: missing")
        return
    width, height = Image.open(path).size
    if width != height or not least <= width <= most:
        errors.append(f"{path.relative_to(ROOT)}: {width}x{height}, must be square, {least}-{most}px")


# Official MCP Registry (schema 2025-12-11 and the registry's own rules).
server = load("server.json")
version = server.get("version")
limit("server.json description", server.get("description"), 100)
limit("server.json title", server.get("title"), 100)
if not re.fullmatch(r"[a-zA-Z0-9.-]+/[a-zA-Z0-9._-]+", server.get("name", "")):
    errors.append("server.json name: invalid")
if server.get("remotes") != [{"type": "streamable-http", "url": URL}]:
    errors.append("server.json remotes: must be the single streamable-http URL")
for icon in server.get("icons", []):
    if len(icon["src"]) > 255 or not icon["src"].startswith("https://"):
        errors.append(f"server.json icon {icon['src']}: https and at most 255 characters")

# Every manifest carries the same version as the registry entry, so a release bumps them together.
manifests = {
    ".claude-plugin/plugin.json": load(".claude-plugin/plugin.json"),
    "openai/plugin.json": load("openai/plugin.json"),
    "gemini-extension.json": load("gemini-extension.json"),
}
marketplace = load(".claude-plugin/marketplace.json")
manifests[".claude-plugin/marketplace.json plugins[0]"] = (marketplace.get("plugins") or [{}])[0]
for path, data in manifests.items():
    if data.get("version") != version:
        errors.append(f"{path}: version {data.get('version')} differs from server.json {version}")

# Every config points at the same URL.
for path, entry in [
    (".mcp.json", load(".mcp.json")["mcpServers"]["jobzeta"]),
    ("openai/mcp.json", load("openai/mcp.json")["mcpServers"]["jobzeta"]),
]:
    if entry.get("url") != URL:
        errors.append(f"{path}: url must be {URL}")
if manifests["gemini-extension.json"]["mcpServers"]["jobzeta"].get("httpUrl") != URL:
    errors.append(f"gemini-extension.json: httpUrl must be {URL}")
if load("openai/mcp.json")["mcpServers"]["jobzeta"]["extensions"]["com.openai"]["auth"] != {"type": "none"}:
    errors.append("openai/mcp.json: auth must be none")

# Claude plugin directory.
claude = manifests[".claude-plugin/plugin.json"]
if not re.fullmatch(r"[a-z0-9-]{1,64}", claude.get("name", "")):
    errors.append(".claude-plugin/plugin.json name: lowercase, digits and hyphens, at most 64")
for key in ("documentationUrl", "supportUrl", "privacyPolicyUrl", "termsOfServiceUrl"):
    https(f".claude-plugin/plugin.json {key}", claude.get(key))
readme_words = len(re.sub(r"```.*?```", "", (ROOT / "README.md").read_text(encoding="utf-8"), flags=re.S).split())
if readme_words < 40:
    errors.append("README.md: needs at least 40 words outside code blocks")
for file in ROOT.rglob("*"):
    if ".git" in file.parts or "dist" in file.parts or not file.is_file():
        continue
    if file.stat().st_size > 256 * 1024:
        errors.append(f"{file.relative_to(ROOT)}: over 256 KiB (Claude plugin limit)")
    if file.name in (".DS_Store", "Thumbs.db", "desktop.ini"):
        errors.append(f"{file.relative_to(ROOT)}: system file")

# OpenAI plugin directory (the stricter final-submission limits).
openai = manifests["openai/plugin.json"]
ext = openai.get("extensions", {}).get("com.openai", {})
ui = ext.get("interface", {})
limit("openai name", openai.get("name"), 64)
limit("openai description", openai.get("description"), 1024)
limit("openai displayName", ui.get("displayName"), 30)
limit("openai shortDescription", ui.get("shortDescription"), 30)
limit("openai longDescription", ui.get("longDescription"), 4000)
limit("openai developerName", ui.get("developerName"), 80)
if len(openai.get("keywords", [])) > 25:
    errors.append("openai keywords: at most 25")
prompts = ui.get("defaultPrompt", [])
if not 1 <= len(prompts) <= 3 or len(set(prompts)) != len(prompts):
    errors.append("openai defaultPrompt: 1-3 unique prompts")
for prompt in prompts:
    limit(f"openai defaultPrompt {prompt!r}", prompt, 128)
    if "@" in prompt or "\n" in prompt:
        errors.append(f"openai defaultPrompt {prompt!r}: one line, no @mentions")
categories = {"Productivity", "Creativity", "Developer Tools", "Business & Operations", "Data & Analytics", "Communication",
              "Education & Research", "Security", "Finance", "Healthcare", "Travel", "Entertainment", "Other"}
if ui.get("category") not in categories:
    errors.append(f"openai category: {ui.get('category')} is not one of {sorted(categories)}")
for key in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
    https(f"openai {key}", ui.get(key))
for key in ("brandColor", "brandColorDark"):
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", ui.get(key, "")):
        errors.append(f"openai {key}: must be #RRGGBB")
for key in ("logo", "logoDark", "composerIcon", "composerIconDark"):
    if key in ui:
        square_image(ROOT / "openai" / ui[key], 48, 4096)
cases = ext.get("review", {}).get("test_cases", {})
if len(cases.get("positive", [])) != 5 or len(cases.get("negative", [])) != 3:
    errors.append("openai review.test_cases: exactly 5 positive and 3 negative")
for case in cases.get("positive", []):
    if not all(case.get(k) for k in ("description", "prompt", "tools_triggered", "expected_behavior")):
        errors.append(f"openai positive case {case.get('prompt')!r}: needs description, prompt, tools_triggered, expected_behavior")
for case in cases.get("negative", []):
    if not all(case.get(k) for k in ("description", "prompt", "expected_behavior")):
        errors.append(f"openai negative case {case.get('prompt')!r}: needs description, prompt, expected_behavior")
placeholders = [m.group(0) for m in re.finditer(r"[^\"]*TODO[^\"]*", json.dumps(openai))]

# Shared skill: front matter name and description limits (Codex counts "jobzeta:<name>").
for skill in (ROOT / "skills").glob("*/SKILL.md"):
    front = re.match(r"---\n(.*?)\n---", skill.read_text(encoding="utf-8"), re.S)
    fields = dict(line.split(": ", 1) for line in front.group(1).splitlines()) if front else {}
    limit(f"{skill.parent.name} skill name", "jobzeta:" + fields.get("name", ""), 64)
    limit(f"{skill.parent.name} skill description", fields.get("description"), 1024)

# Directory images.
square_image(ROOT / "assets/icon-512.png", 512, 512)
square_image(ROOT / "assets/icon-400.png", 400, 400)
try:
    from PIL import Image

    shots = sorted((ROOT / "assets/carousel").glob("*.png"))
    if not 3 <= len(shots) <= 5:
        errors.append("assets/carousel: Claude needs 3-5 screenshots")
    for shot in shots:
        if Image.open(shot).size[0] < 1000:
            errors.append(f"{shot.relative_to(ROOT)}: Claude carousel images must be at least 1000px wide")
except ImportError:
    pass


def rpc(method: str, params: dict | None = None):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params or {}}).encode()
    request = urllib.request.Request(URL, body, {"content-type": "application/json",
                                                 "accept": "application/json, text/event-stream",
                                                 "user-agent": "jobzeta-mcp-build"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.load(response)["result"]


if "--live" in sys.argv:
    init = rpc("initialize", {"protocolVersion": "2025-11-25", "capabilities": {}, "clientInfo": {"name": "build", "version": "1"}})
    if init["serverInfo"]["version"] != version:
        errors.append(f"live server version {init['serverInfo']['version']} differs from server.json {version}")
    for tool in rpc("tools/list")["tools"]:
        name = tool["name"]
        hints = tool.get("annotations", {})
        if len(name) > 64 or not tool.get("title"):
            errors.append(f"live tool {name}: needs a title and a name of at most 64 characters")
        for hint in ("readOnlyHint", "destructiveHint", "openWorldHint"):
            if not isinstance(hints.get(hint), bool):
                errors.append(f"live tool {name}: {hint} must be an explicit boolean (OpenAI review)")
        if hints.get("readOnlyHint") and hints.get("destructiveHint"):
            errors.append(f"live tool {name}: read-only tools must not be destructive")
        if not tool.get("outputSchema"):
            errors.append(f"live tool {name}: no outputSchema (OpenAI review)")
    print(f"live: {init['serverInfo']['name']} {init['serverInfo']['version']} ok")

for warning in warnings:
    print("warning:", warning)
if errors:
    print("\n".join(f"error: {e}" for e in errors))
    sys.exit(1)
if placeholders and "--release" in sys.argv:
    print("error: replace these placeholders in openai/plugin.json first:", *placeholders, sep="\n  ")
    sys.exit(1)


def zip_dir(target: pathlib.Path, files: dict[str, pathlib.Path]):
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for name, source in sorted(files.items()):
            archive.write(source, name)
    print(f"built {target.relative_to(ROOT)} ({len(files)} files)")


DIST.mkdir(exist_ok=True)
# OpenAI: plugin root at the archive root, skills copied in from the shared folder.
openai_files = {p.relative_to(ROOT / "openai").as_posix(): p for p in (ROOT / "openai").rglob("*") if p.is_file()}
openai_files |= {("skills/" + p.relative_to(ROOT / "skills").as_posix()): p for p in (ROOT / "skills").rglob("*") if p.is_file()}
suffix = "-DRAFT" if placeholders else ""
zip_dir(DIST / f"jobzeta-openai-plugin-{version}{suffix}.zip", openai_files)
if placeholders:
    print("draft only: openai/plugin.json still has placeholders:", *placeholders, sep="\n  ")
print("ok")
