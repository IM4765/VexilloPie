@echo off
setlocal enabledelayedexpansion

set "SRC_URL=https://raw.githubusercontent.com/IM4765/VexilloPie2/main/index.html"
set "DEST_HTML=templates\my-app\index.html"
set "SPEC_FILE=specs\my-app.json"

echo 1. Downloading latest index.html from VexilloPie2...
curl -fsSL "%SRC_URL%" -o "%DEST_HTML%"
if errorlevel 1 (
  echo ERROR: Failed to download index.html.
  pause
  exit /b 1
)

echo 2. Bumping version_code in specs\my-app.json...
powershell -NoProfile -Command "$p='%SPEC_FILE%'; $raw=Get-Content -Raw -Encoding UTF8 $p; $json=$raw | ConvertFrom-Json; $json.version_code = ([int]$json.version_code + 1); $out=($json | ConvertTo-Json -Depth 10); [System.IO.File]::WriteAllText((Resolve-Path $p), $out, [System.Text.UTF8Encoding]::new($false))"
if errorlevel 1 (
  echo ERROR: Failed to update version_code.
  pause
  exit /b 1
)

echo 3. Running inject.py...
python inject.py
if errorlevel 1 (
  echo ERROR: inject.py failed.
  pause
  exit /b 1
)

echo 4. Running validate_and_stage.py...
python scripts\validate_and_stage.py
if errorlevel 1 (
  echo ERROR: validate_and_stage.py failed.
  pause
  exit /b 1
)

echo 5. Pushing to GitHub...
git add .
git commit -m "Update VexilloPie and bump version_code"
git push

echo.
echo ALL DONE! Go to GitHub Actions to download your APK.
pause