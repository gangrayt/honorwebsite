"""Fandom wiki'deki "Partners and Counters" bölümünü veri.json'a ekler.

Kullanım: python3 araclar/sayac.py veri.json

Her kahramana `sayac` alanı yazılır: {guclu, zayif, ortak}. Adlar sitedeki `ad` alanıyla tutulur.
Wiki'de bu bölüm kahramanların küçük bir kısmında dolu; ters yönler (A, B'ye karşı güçlüyse B, A'ya
karşı zayıftır) sayfada hesaplanır, burada yalnız wiki'nin yazdığı tutulur.
"""
import json, re, sys, time, urllib.parse, urllib.request

API = "https://honor-of-kings.fandom.com/api.php"
BOLUM = {"guclu": "Strong Against", "zayif": "Weak Against", "ortak": "Best Partner"}

yol = sys.argv[1]
v = json.load(open(yol, encoding="utf-8"))
K = v["kahraman"]
sayfa = {(h.get("fandom") or h["ad"]): h for h in K}
adlar = {}
for h in K:
    for x in (h["ad"], h.get("fandom") or ""):
        if x:
            adlar[x.lower()] = h["ad"]


def al(basliklar):
    q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "content", "rvslots": "main",
                                "titles": "|".join(basliklar), "format": "json", "redirects": 1})
    istek = urllib.request.Request(f"{API}?{q}", headers={"User-Agent": "hok-rehber/1.0"})
    return json.load(urllib.request.urlopen(istek, timeout=30))


# Wiki bazı bağlantılarda kahramanların eski adını kullanıyor.
ESKI = {"prince of lanling": "Gao Changgong", "princess frost": "Wang Zhaojun"}
adlar.update(ESKI)
bilinmeyen = set()
dolu = 0
basliklar = list(sayfa)
for i in range(0, len(basliklar), 40):
    r = al(basliklar[i:i + 40])["query"]
    yon = {x["from"]: x["to"] for x in r.get("redirects", []) + r.get("normalized", [])}
    ters = {}
    for a, b in yon.items():
        ters.setdefault(b, a)
    for p in r["pages"].values():
        baslik = ters.get(p["title"], p["title"])
        h = sayfa.get(baslik) or sayfa.get(p["title"])
        if not h:
            continue
        t = p.get("revisions", [{}])[0].get("slots", {}).get("main", {}).get("*", "")
        s = {}
        for k, etiket in BOLUM.items():
            m = re.search(r"\|-\|" + re.escape(etiket) + r"=\s*<gallery[^>]*>(.*?)</gallery>", t, re.S)
            liste = []
            for ham in re.findall(r"\|link=([^\n|]+)", m.group(1)) if m else []:
                ad = adlar.get(ham.strip().lower())
                if not ad:
                    bilinmeyen.add(ham.strip())
                elif ad != h["ad"] and ad not in liste:
                    liste.append(ad)
            s[k] = liste
        h["sayac"] = s
        dolu += bool(s["guclu"] or s["zayif"] or s["ortak"])
    time.sleep(1)

for h in K:
    h.setdefault("sayac", {"guclu": [], "zayif": [], "ortak": []})
json.dump(v, open(yol, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(f"{len(K)} kahraman, {dolu} tanesinde wiki sayaç verisi var")
if bilinmeyen:
    print("Eşleşmeyen adlar:", sorted(bilinmeyen))
