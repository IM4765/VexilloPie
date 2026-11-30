import json
import os
import re
import shutil
import sys
from pathlib import Path

if len(sys.argv) < 3:
    print("Usage: python validate_and_stage.py <spec.json> <android_wrapper_dir>")
    sys.exit(1)

spec_path = Path(sys.argv[1])
wrapper_dir = Path(sys.argv[2])

if not spec_path.exists():
    print(f"ERROR: Spec file not found: {spec_path}")
    sys.exit(1)

spec = json.loads(spec_path.read_text(encoding="utf-8"))

app_name = str(spec.get("app_name", "")).strip()
package_id = str(spec.get("package_id", "")).strip()
version_code = spec.get("version_code")
version_name = str(spec.get("version_name", "")).strip()
allow_external = bool(spec.get("allow_external_urls", False))
html_source = Path(str(spec.get("html_source", "")).strip())

if not app_name or not version_name:
    print("ERROR: app_name and version_name are required.")
    sys.exit(1)

if not re.match(r"^[a-z][a-z0-9_]*(\.[a-z][a-z0-9_]*)+$", package_id):
    print(f"ERROR: Invalid package_id '{package_id}'. Use format like com.example.myapp")
    sys.exit(1)

if not isinstance(version_code, int) or version_code < 1:
    print("ERROR: version_code must be a positive integer (1, 2, 3...).")
    sys.exit(1)

if not html_source.exists() or not html_source.is_file():
    print(f"ERROR: HTML file not found: {html_source}")
    sys.exit(1)

html_text = html_source.read_text(encoding="utf-8", errors="replace")
if not html_text.strip():
    print("ERROR: index.html is empty.")
    sys.exit(1)

urls = sorted(set(re.findall(r"https?://[^\s\"'<>)]+", html_text)))
if urls:
    print(f"INFO: Found {len(urls)} external URL(s). allow_external_urls={allow_external}")

assets_dir = wrapper_dir / "app" / "src" / "main" / "assets"
assets_dir.mkdir(parents=True, exist_ok=True)
shutil.copy2(html_source, assets_dir / "index.html")
print(f"Staged {html_source} -> {assets_dir / 'index.html'}")

gradle_file = wrapper_dir / "app" / "build.gradle.kts"
if gradle_file.exists():
    g = gradle_file.read_text(encoding="utf-8")
    g = re.sub(r'applicationId\s*=\s*"[^"]+"', f'applicationId = "{package_id}"', g)
    g = re.sub(r"versionCode\s*=\s*\d+", f"versionCode = {version_code}", g)
    g = re.sub(r'versionName\s*=\s*"[^"]+"', f'versionName = "{version_name}"', g)
    safe_name = app_name.replace('"', '\\"')
    if 'resValue("string", "app_name"' in g:
        g = re.sub(
            r'resValue\("string",\s*"app_name",\s*"[^"]*"\)',
            f'resValue("string", "app_name", "{safe_name}")',
            g,
        )
    else:
        g = re.sub(
            r"(defaultConfig\s*\{)",
            f'\\1\n        resValue("string", "app_name", "{safe_name}")',
            g,
            count=1,
        )
    gradle_file.write_text(g, encoding="utf-8")
    print("Updated app/build.gradle.kts")

slug = re.sub(r"[^a-z0-9-]+", "-", app_name.lower()).strip("-") or "android-app"
artifact_name = f"{slug}-v{version_code}"

gh_env = os.environ.get("GITHUB_ENV")
if gh_env:
    with open(gh_env, "a", encoding="utf-8") as f:
        f.write(f"ARTIFACT_NAME={artifact_name}\n")

print(f"ARTIFACT_NAME={artifact_name}")