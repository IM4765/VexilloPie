from pathlib import Path

target = Path("templates/my-app/index.html")
text = target.read_text(encoding="utf-8")

if "VexilloPieOfflineDB" in text:
    print("Already present in templates/my-app/index.html")
else:
    script_block = """
<script>
(function () {
  const DB_NAME = "VexilloPieOfflineDB";
  const DB_VERSION = 1;
  const STORE_NAME = "flagPacks";
  const PACK_ID = "global_extended_v1";
  const PACK_URL = "https://raw.githubusercontent.com/IM4765/android-html-packager/main/packs/flags-pack.json";

  function toRawTuple(item, idx) {
    if (Array.isArray(item) && item.length >= 7) return item;
    const code = String(item.code || item.iso3 || item.id || `EXT${idx + 1}`).toUpperCase().slice(0, 6);
    const name = String(item.name || `Flag ${idx + 1}`);
    const region = String(item.region || item.category || "Extended");
    const capital = String(item.capital || item.era || "—");
    const languages = String(item.languages || item.language || "—");
    const currency = String(item.currency || item.category || "—");
    const colors = Array.isArray(item.colors) && item.colors.length
      ? item.colors.map((c) => [
          String(c.name || "Color"),
          String(c.hex || "#38bdf8"),
          String(c.pantone || "—"),
          Number(c.pct) || 0
        ])
      : [["Flag", "#38bdf8", "—", 100]];
    return [code, name, region, capital, languages, currency, colors];
  }

  function mergeIntoRawCountries(items) {
    if (typeof RAW_COUNTRIES === "undefined" || !Array.isArray(RAW_COUNTRIES) || !Array.isArray(items)) return 0;
    const existingNames = new Set(RAW_COUNTRIES.map((row) => String(row[1] || "").trim().toLowerCase()));
    let added = 0;
    items.forEach((rawItem, i) => {
      const tuple = toRawTuple(rawItem, i);
      const key = String(tuple[1] || "").trim().toLowerCase();
      if (key && !existingNames.has(key)) {
        RAW_COUNTRIES.push(tuple);
        existingNames.add(key);
        added += 1;
      }
    });
    if (added > 0 && typeof render === "function") {
      render();
    }
    return added;
  }

  function openDB() {
    return new Promise((resolve, reject) => {
      const req = indexedDB.open(DB_NAME, DB_VERSION);
      req.onupgradeneeded = (e) => {
        const db = e.target.result;
        if (!db.objectStoreNames.contains(STORE_NAME)) {
          db.createObjectStore(STORE_NAME, { keyPath: "id" });
        }
      };
      req.onsuccess = () => resolve(req.result);
      req.onerror = () => reject(req.error);
    });
  }

  function getCached(db) {
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE_NAME, "readonly");
      const req = tx.objectStore(STORE_NAME).get(PACK_ID);
      req.onsuccess = () => resolve(req.result ? req.result.items : null);
      req.onerror = () => reject(req.error);
    });
  }

  function setCached(db, items) {
    return new Promise((resolve, reject) => {
      const tx = db.transaction(STORE_NAME, "readwrite");
      tx.objectStore(STORE_NAME).put({ id: PACK_ID, items, savedAt: Date.now() });
      tx.oncomplete = () => resolve(true);
      tx.onerror = () => reject(tx.error);
    });
  }

  async function syncPack(forceRefresh = false) {
    try {
      const db = await openDB();
      if (!forceRefresh) {
        const cached = await getCached(db);
        if (Array.isArray(cached) && cached.length) {
          mergeIntoRawCountries(cached);
          return;
        }
      }
      if (navigator.onLine) {
        const res = await fetch(PACK_URL, { cache: "no-store" });
        if (res.ok) {
          const items = await res.json();
          if (Array.isArray(items)) {
            await setCached(db, items);
            mergeIntoRawCountries(items);
          }
        }
      }
    } catch (err) {
      console.warn("VexilloPie offline pack sync:", err);
    }
  }

  window.VexilloOfflinePack = {
    syncNow: () => syncPack(true),
    loadCached: () => syncPack(false)
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", () => syncPack(false));
  } else {
    syncPack(false);
  }
})();
</script>
"""

    lower = text.lower()
    pos = lower.rfind("</body>")
    if pos == -1:
        pos = lower.rfind("</html>")
    if pos == -1:
        updated = text + script_block
    else:
        updated = text[:pos] + script_block + text[pos:]

    target.write_text(updated, encoding="utf-8")
    print("Successfully updated templates/my-app/index.html")