"""Betiklerin ortak yardımcıları: web isteği, Fandom wikitext ve infobox, Türkçe sözlükler."""
import json, re, time, urllib.parse, urllib.request
import sys

RESMI = "https://world.honorofkings.com"
FANDOM = "https://honor-of-kings.fandom.com/api.php"
UA = {"User-Agent": "honorwebsite/1.0"}


def al(url, ikili=False):
    for d in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
                b = r.read()
                return b if ikili else json.loads(b)
        except Exception as e:
            if d == 3:
                print("HATA", url, e, file=sys.stderr)
                return None
            time.sleep(2 * (d + 1))


def wikitext(sayfa):
    q = urllib.parse.urlencode(dict(action="parse", page=sayfa, prop="wikitext", format="json", redirects=1))
    d = al(f"{FANDOM}?{q}")
    return (d or {}).get("parse", {}).get("wikitext", {}).get("*")


def infobox(t):
    """{{Infobox ...}} içindeki |anahtar=değer çiftleri (çok satırlı değerler dahil)."""
    m = re.search(r"\{\{Infobox[^|]*", t or "")
    if not m:
        return {}
    i, derin = m.start(), 0
    while i < len(t):
        if t.startswith("{{", i):
            derin += 1; i += 2; continue
        if t.startswith("}}", i):
            derin -= 1; i += 2
            if derin == 0:
                break
            continue
        i += 1
    govde = t[m.end():i - 2]
    alanlar, parca, derin = [], "", 0
    j = 0
    while j < len(govde):
        c2 = govde[j:j + 2]
        if c2 in ("{{", "[["):
            derin += 1; parca += c2; j += 2; continue
        if c2 in ("}}", "]]"):
            derin -= 1; parca += c2; j += 2; continue
        if govde[j] == "|" and derin == 0:
            alanlar.append(parca); parca = ""; j += 1; continue
        parca += govde[j]; j += 1
    alanlar.append(parca)
    s = {}
    for a in alanlar:
        if "=" in a:
            k, v = a.split("=", 1)
            s[k.strip()] = v.strip()
    return s


# Fandom uzmanlıkları (specialty) → Türkçe. Yeni bir değer çıkarsa buraya eklenir.
UZ = {"Gap-Close": "Mesafe kapatma", "Crowd Control": "Kitle kontrolü", "CC": "Kitle kontrolü", "Cleanup": "Temizlik (bitirici)",
      "Team Buffs": "Takım güçlendirme", "Ranged Harass": "Uzaktan taciz", "Sustained Damage": "Sürekli hasar", "Initiate": "Savaşı başlatma",
      "Recovery": "İyileşme", "Poke": "Uzaktan dürtme", "Burst": "Ani hasar", "Heal": "İyileştirme", "Frozen": "Dondurma", "Shield": "Kalkan",
      "Pushing": "Kule yıkma", "Push": "Kule yıkma", "Sorcery": "Büyü", "Burst Assassin": "Ani hasarlı suikastçı",
      "Maximum Attack Speed": "Yüksek saldırı hızı", "Resurrect": "Diriltme", "All Specialty": "Her alanda", "Lifesteal": "Can çalma",
      "Distance Increases Damage": "Uzaklık arttıkça hasar artar", "Support": "Destek", "Carry": "Takımı taşıma", "Traverse Terrain": "Araziden geçme",
      "Damage Absorption": "Hasar emme", "Dash": "Atılma", "Solo": "Tek başına", "Group Damage": "Alan hasarı", "Damage Reduction": "Hasar azaltma",
      "Tank": "Tank", "True Damage": "Gerçek hasar", "Teleport": "Işınlanma", "Sustained Crowd Control": "Sürekli kitle kontrolü",
      "Flexible": "Esnek", "Long Range Vision": "Uzak görüş"}
BOLGE = {"Gün Batımı": "Günbatımı"}
# Fandom koridorları (lane) → sitedeki koridor adları.
KORIDOR = {"Farm Lane": "Kasma", "Mid Lane": "Orta", "Clash Lane": "Çatışma", "Jungling": "Orman", "Roaming": "Gezici",
           "All Lane": "Her koridor"}


def bas(s):
    s = (s or "").strip()
    if s in ("-", "？", "?"):
        return ""
    ilk = {"i": "İ", "ı": "I"}.get(s[:1], s[:1].upper())
    return ilk + s[1:]
