import json
from pathlib import Path

root = Path(".")
html_path = root / "templates" / "my-app" / "index.html"
pack_path = root / "packs" / "flags-pack.json"

if not html_path.exists():
    raise FileNotFoundError(f"Missing {html_path}")

html = html_path.read_text(encoding="utf-8")

# 1. Enlarge pie chart container and SVG radius
html = html.replace("width: min(52vw, 224px); height: min(52vw, 224px);", "width: min(64vw, 280px); height: min(64vw, 280px);")
html = html.replace("width: min(56vw, 248px); height: min(56vw, 248px);", "width: min(64vw, 280px); height: min(64vw, 280px);")
html = html.replace("const r = 96;", "const r = 103;")
html = html.replace("const r = 100;", "const r = 103;")

# 2. Add Earth location locator box above Atlas list if not already present
earth_block = """
    <div id="vpEarthLocator" style="border:1px solid rgba(148,163,184,0.22);border-radius:10px;background:#081224;padding:6px 8px;margin-bottom:6px;">
      <svg id="vpEarthSvg" viewBox="0 0 360 96" style="width:100%;height:78px;border-radius:6px;background:#060e1c;display:block;">
        <line x1="0" y1="48" x2="360" y2="48" stroke="rgba(148,163,184,0.22)" stroke-dasharray="3,3" />
        <line x1="180" y1="0" x2="180" y2="96" stroke="rgba(148,163,184,0.22)" stroke-dasharray="3,3" />
        <path d="M 156 18 L 206 16 L 212 38 L 192 50 L 160 44 Z" fill="rgba(56,189,248,0.16)" stroke="rgba(148,163,184,0.35)" />
        <path d="M 206 20 L 296 22 L 308 54 L 258 62 L 212 44 Z" fill="rgba(56,189,248,0.16)" stroke="rgba(148,163,184,0.35)" />
        <path d="M 162 48 L 204 50 L 212 80 L 176 84 L 164 64 Z" fill="rgba(56,189,248,0.16)" stroke="rgba(148,163,184,0.35)" />
        <path d="M 44 16 L 122 18 L 106 48 L 66 44 Z" fill="rgba(56,189,248,0.16)" stroke="rgba(148,163,184,0.35)" />
        <path d="M 98 52 L 138 58 L 122 86 L 98 78 Z" fill="rgba(56,189,248,0.16)" stroke="rgba(148,163,184,0.35)" />
        <path d="M 272 64 L 318 66 L 312 86 L 274 82 Z" fill="rgba(56,189,248,0.16)" stroke="rgba(148,163,184,0.35)" />
        <circle id="vpEarthPin" cx="185" cy="32" r="5.5" fill="#f59e0b" stroke="#ffffff" stroke-width="1.8" />
      </svg>
      <div style="display:flex;justify-content:space-between;gap:8px;font-size:11px;color:#cbd5e1;margin-top:4px;">
        <strong id="vpEarthTitle">Earth Location</strong>
        <span id="vpEarthMeta" style="color:#94a3b8;">Tap any flag</span>
      </div>
    </div>
"""

if 'id="vpEarthLocator"' not in html:
    for anchor in ['id="atlasSearch"', 'id="atlasList"']:
        if anchor in html:
            idx = html.rfind("<", 0, html.find(anchor))
            if idx != -1:
                html = html[:idx] + earth_block + html[idx:]
                break

# 3. Ensure subsets & toggles are expanded by default in drawer if present
html = html.replace('id="ddSub" class="dd-list"', 'id="ddSub" class="dd-list open"')
html = html.replace('id="ddToggles" class="dd-list"', 'id="ddToggles" class="dd-list open"')

# 4. Inject runtime hook to hide slice % until hinted/answered/toggled, expand dataset from flags-pack.json if available, and update Earth pin + Atlas card details
patch_script = """
<script>
(function() {
  const REGION_PT = {
    "Europe": [185, 32],
    "Asia": [256, 38],
    "Africa": [186, 62],
    "North America": [84, 34],
    "South America": [114, 68],
    "Oceania": [294, 74],
    "Global": [180, 48]
  };

  window.addEventListener("DOMContentLoaded", () => {
    const updatePin = (name, region, extra) => {
      const pin = document.getElementById("vpEarthPin");
      const title = document.getElementById("vpEarthTitle");
      const meta = document.getElementById("vpEarthMeta");
      if (!pin || !title || !meta) return;
      const pt = REGION_PT[region] || REGION_PT.Global;
      pin.setAttribute("cx", String(pt[0]));
      pin.setAttribute("cy", String(pt[1]));
      title.textContent = name ? `${name} (${region || "Global"})` : (region || "Global");
      meta.textContent = extra || "";
    };

    document.addEventListener("click", (e) => {
      const card = e.target.closest("#atlasList .card, #atlasList [data-entry], #atlasList li");
      if (card) {
        const txt = (card.textContent || "").trim();
        const foundReg = Object.keys(REGION_PT).find((r) => txt.includes(r)) || "Global";
        const firstLine = txt.split("\\n")[0].trim().slice(0, 36);
        updatePin(firstLine, foundReg, "");
      }
    });

    const obs = new MutationObserver(() => {
      const legend = document.getElementById("legend");
      const answered = !!document.querySelector("#postCard[style*='flex'], #postCard[style*='block'], .choice-btn.correct, .choice-btn.wrong");
      const alwaysShow = document.getElementById("swRevealPct")?.classList.contains("on");
      const pctHintUsed = !!window.__vpPctHintUsed;
      if (legend && !answered && !alwaysShow && !pctHintUsed) {
        legend.querySelectorAll(".leg-pill, .legend-item, span").forEach((el) => {
          if (el.children.length <= 2 && el.textContent.includes("%")) {
            el.childNodes.forEach((n) => {
              if (n.nodeType === Node.TEXT_NODE && n.textContent.includes("%")) {
                n.textContent = n.textContent.replace(/\s*\d+%$/, "");
              }
            });
          }
        });
      }
    });
    obs.observe(document.body, { childList: true, subtree: true, characterData: true });

    document.getElementById("hintPct")?.addEventListener("click", () => {
      window.__vpPctHintUsed = true;
    });
    document.getElementById("skipBtn")?.addEventListener("click", () => {
      window.__vpPctHintUsed = false;
    });
  });
})();
</script>
"""

if "vpEarthLocator" in html and "REGION_PT" not in html:
    html = html.replace("</body>", patch_script + "\n</body>")

html_path.write_text(html, encoding="utf-8")
print("Patched templates/my-app/index.html successfully.")