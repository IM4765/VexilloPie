from pathlib import Path

root = Path(".")
html_path = root / "templates" / "my-app" / "index.html"

if not html_path.exists():
    raise FileNotFoundError(f"Missing {html_path}")

html = html_path.read_text(encoding="utf-8")

# 1. Enlarge pie chart container and SVG radius
html = html.replace("padding: 7px 8px;", "padding: 5px 7px;")
html = html.replace("gap: 5px; min-height: 0; overflow: hidden;", "gap: 3px; min-height: 0; overflow: hidden;")
html = html.replace("width: min(52vw, 224px); height: min(52vw, 224px);", "width: min(82vw, 370px); height: min(82vw, 370px);")
html = html.replace("width: min(56vw, 248px); height: min(56vw, 248px);", "width: min(82vw, 370px); height: min(82vw, 370px);")
html = html.replace("width: min(64vw, 280px); height: min(64vw, 280px);", "width: min(82vw, 370px); height: min(82vw, 370px);")
html = html.replace('viewBox="-110 -110 220 220"', 'viewBox="-112 -112 224 224"')
html = html.replace("const r = 96;", "const r = 108;")
html = html.replace("const r = 100;", "const r = 108;")
html = html.replace("const r = 103;", "const r = 108;")

compact_css = """
<style id="vpFocusOverrides">
  .stage { grid-template-rows: auto auto auto 1fr auto !important; gap: 3px !important; }
  .hint-btn { height: 25px !important; font-size: 11px !important; }
  .pie-zone { justify-content: center !important; gap: 3px !important; }
  .pie-svg { width: min(82vw, 370px) !important; height: min(82vw, 370px) !important; }
  .choice-btn { min-height: 36px !important; max-height: 42px !important; }
</style>
"""
if 'id="vpFocusOverrides"' not in html:
    html = html.replace("</head>", compact_css + "\n</head>")

if 'id="openScorecardBtn"' not in html:
    html = html.replace(
        'id="openManualBtn"',
        'id="openScorecardBtn" class="hint-btn">📊 Scorecard</button>\n      <button id="openManualBtn"'
    )

# Remove any existing vpBehaviorUpgrade block so we cleanly replace it
start_tag = '<script id="vpBehaviorUpgrade">'
end_tag = '</script>'
if start_tag in html:
    s_idx = html.index(start_tag)
    e_idx = html.find(end_tag, s_idx)
    if e_idx != -1:
        html = html[:s_idx] + html[e_idx + len(end_tag):]

behavior_script = """<script id="vpBehaviorUpgrade">
(function() {
  const STATS_KEY = "vexillopie_scorecard_v1";
  const defaultStats = () => ({
    totalScore: 0,
    rounds: 0,
    correct: 0,
    wrong: 0,
    currentStreak: 0,
    bestStreak: 0,
    byMode: { choice: 0, type: 0, compare: 0, blind: 0 }
  });

  let stats = defaultStats();
  try {
    const saved = JSON.parse(localStorage.getItem(STATS_KEY) || "null");
    if (saved && typeof saved === "object") stats = Object.assign(defaultStats(), saved);
  } catch (_) {}

  let autoAdvanceTimer = null;
  let pctHintForCurrentRound = false;

  function clearAutoAdvance() {
    if (autoAdvanceTimer) {
      clearTimeout(autoAdvanceTimer);
      autoAdvanceTimer = null;
    }
  }

  function saveStats() {
    try { localStorage.setItem(STATS_KEY, JSON.stringify(stats)); } catch (_) {}
  }

  function isRoundAnswered() {
    const postCard = document.getElementById("postCard");
    const postVisible = postCard && getComputedStyle(postCard).display !== "none";
    const choicePicked = !!document.querySelector(".choice-btn.correct, .choice-btn.wrong");
    const typeInput = document.querySelector("#answersZone input[type='text']");
    const typeLocked = !!(typeInput && typeInput.disabled);
    return postVisible || choicePicked || typeLocked;
  }

  function scrubPercentagesIfHidden() {
    const alwaysShow = !!document.getElementById("swRevealPct")?.classList.contains("on");
    if (alwaysShow || pctHintForCurrentRound || isRoundAnswered()) return;

    const containers = [
      document.getElementById("legend"),
      document.querySelector(".pie-zone"),
      document.getElementById("answersZone")
    ].filter(Boolean);

    const pctRe = /\s*[+-]?\d+(?:\.\d+)?\s*%/g;

    containers.forEach((rootEl) => {
      const walker = document.createTreeWalker(rootEl, NodeFilter.SHOW_TEXT);
      const textNodes = [];
      let n;
      while ((n = walker.nextNode())) {
        if (n.nodeValue && n.nodeValue.includes("%")) {
          textNodes.push(n);
        }
      }
      textNodes.forEach((tn) => {
        const cleaned = tn.nodeValue.replace(pctRe, "").replace(/\s{2,}/g, " ").trim();
        tn.nodeValue = cleaned;
      });
    });
  }

  function achievementsFor(st) {
    return [
      { name: "First Pie", desc: "Answer 1 round correctly", unlocked: st.correct >= 1 },
      { name: "Hot Streak (5)", desc: "Reach a streak of 5", unlocked: st.bestStreak >= 5 },
      { name: "Sharp Eye (15)", desc: "Answer 15 rounds correctly", unlocked: st.correct >= 15 },
      { name: "Century Club", desc: "Reach 100+ total points", unlocked: st.totalScore >= 100 },
      { name: "Vexillologist", desc: "Play 25 rounds", unlocked: st.rounds >= 25 }
    ];
  }

  function renderScorecardModal() {
    const titleEl = document.getElementById("infoTitle");
    const bodyEl = document.getElementById("infoBody");
    const modalEl = document.getElementById("infoModal");
    const backdropEl = document.getElementById("backdrop");
    if (!titleEl || !bodyEl || !modalEl) return;

    const acc = stats.rounds ? Math.round((stats.correct / stats.rounds) * 100) : 0;
    const achHtml = achievementsFor(stats).map((a) =>
      `<div style="display:flex;justify-content:space-between;align-items:center;padding:4px 0;border-top:1px solid rgba(148,163,184,0.12);">
        <div><strong>${a.unlocked ? "🏆" : "🔒"} ${a.name}</strong><div style="font-size:10px;color:#94a3b8;">${a.desc}</div></div>
        <span style="font-size:10px;font-weight:700;color:${a.unlocked ? "#22c55e" : "#94a3b8"};">${a.unlocked ? "UNLOCKED" : "LOCKED"}</span>
      </div>`
    ).join("");

    titleEl.textContent = "📊 Scorecard";
    bodyEl.innerHTML = `
      <div class="card open">
        <div class="card-title"><span>Performance</span><span>${acc}% ACC</span></div>
        <div class="card-body">
          <div><strong>Total Score:</strong> ${stats.totalScore}</div>
          <div><strong>Results:</strong> ${stats.correct} ✓ / ${stats.wrong} ✕ (${stats.rounds} rounds)</div>
          <div><strong>Streaks:</strong> Current ${stats.currentStreak} 🔥 • Best ${stats.bestStreak}</div>
          <div><strong>By Mode:</strong> Choice ${stats.byMode.choice || 0} • Type ${stats.byMode.type || 0} • Compare ${stats.byMode.compare || 0} • Blind ${stats.byMode.blind || 0}</div>
        </div>
      </div>
      <div class="card open">
        <div class="card-title"><span>Achievements</span></div>
        <div class="card-body">${achHtml}</div>
      </div>
    `;
    clearAutoAdvance();
    document.getElementById("drawer")?.classList.remove("open");
    backdropEl?.classList.add("open");
    modalEl.classList.add("open");
  }

  window.addEventListener("DOMContentLoaded", () => {
    scrubPercentagesIfHidden();
    document.getElementById("openScorecardBtn")?.addEventListener("click", renderScorecardModal);

    document.getElementById("hintPct")?.addEventListener("click", () => {
      pctHintForCurrentRound = true;
    });

    ["skipBtn", "prevBtn"].forEach((id) => {
      document.getElementById(id)?.addEventListener("click", () => {
        pctHintForCurrentRound = false;
        clearAutoAdvance();
        setTimeout(scrubPercentagesIfHidden, 0);
      });
    });

    document.getElementById("togRevealPct")?.addEventListener("click", () => {
      setTimeout(scrubPercentagesIfHidden, 0);
    });

    // Single-open card behavior throughout the app
    document.addEventListener("click", (e) => {
      const trigger = e.target.closest(".card-title");
      if (!trigger) return;
      const clickedCard = trigger.closest(".card");
      if (!clickedCard) return;
      const container = clickedCard.parentElement;
      if (!container) return;

      const wasOpen = clickedCard.classList.contains("open");
      container.querySelectorAll(".card.open").forEach((c) => {
        if (c !== clickedCard) c.classList.remove("open");
      });
      container.querySelectorAll(".card.selected").forEach((c) => {
        if (c !== clickedCard) c.classList.remove("selected");
      });

      clickedCard.classList.toggle("open", !wasOpen);
      if (container.id === "atlasList") {
        clickedCard.classList.add("selected");
      }
    }, true);

    ["menuBtn", "atlasBtn"].forEach((id) => {
      document.getElementById(id)?.addEventListener("click", clearAutoAdvance);
    });

    let lastHandledRoundKey = "";
    const obs = new MutationObserver(() => {
      scrubPercentagesIfHidden();

      const toastEl = document.getElementById("toast");
      const toastTxt = (document.getElementById("toastText")?.textContent || "").trim();
      const roundTag = document.getElementById("roundLabel")?.textContent || "";
      if (!toastEl || !toastEl.classList.contains("show") || !toastTxt) return;

      const isWin = toastTxt.startsWith("✓");
      const isLoss = toastTxt.startsWith("✕");
      if (!isWin && !isLoss) return;

      const key = `${roundTag}:${toastTxt}`;
      if (key === lastHandledRoundKey) return;
      lastHandledRoundKey = key;

      const scoreNow = Number(document.getElementById("scoreVal")?.textContent || 0);
      const streakNow = Number(document.getElementById("streakVal")?.textContent || 0);
      const modeLbl = (document.getElementById("lblMode")?.textContent || "choice").toLowerCase();

      stats.totalScore = scoreNow;
      stats.rounds += 1;
      if (isWin) stats.correct += 1;
      else stats.wrong += 1;
      stats.currentStreak = streakNow;
      if (streakNow > stats.bestStreak) stats.bestStreak = streakNow;
      stats.byMode[modeLbl] = (stats.byMode[modeLbl] || 0) + (isWin ? 1 : 0);
      saveStats();

      clearAutoAdvance();
      autoAdvanceTimer = setTimeout(() => {
        const modalOpen = !!document.querySelector(".modal.open, .drawer.open");
        if (!modalOpen) {
          pctHintForCurrentRound = false;
          document.getElementById("skipBtn")?.click();
        }
      }, 2200);
    });

    obs.observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true });
  });
})();
</script>"""

if "</body>" in html:
    html = html.replace("</body>", behavior_script + "\n</body>")

html_path.write_text(html, encoding="utf-8")
print("Updated index.html with strict percentage hiding.")