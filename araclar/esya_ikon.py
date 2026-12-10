#!/usr/bin/env python3
"""Eşya simgelerini Fandom wiki'den indirir, 96 piksel WebP yapar ve veri.json'a `ikon` alanını yazar.

Kullanım: python3 araclar/esya_ikon.py veri.json

Görsel, eşya sayfasındaki `Infobox item` içindeki `image1` dosyasıdır (oyundaki simge, çoğu 87×87 PNG).
Simgesi zaten olan eşyalar yeniden indirilmez; yenilemek için esya/ klasöründeki dosya silinir.
"""
import io, json, pathlib, re, sys, time, urllib.parse

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ortak import FANDOM, al  # noqa: E402
from PIL import Image  # noqa: E402

YOL = pathlib.Path(sys.argv[1])
KLASOR = YOL.parent / "esya"
BOYUT = 96


def dosya_adi(ad):
    return re.sub(r"[^a-z0-9]+", "-", ad.lower()).strip("-") + ".webp"


def sorgu(**q):
    return al(f"{FANDOM}?{urllib.parse.urlencode(dict(format='json', **q))}") or {}


v = json.loads(YOL.read_text(encoding="utf-8"))
E = v["esya"]
KLASOR.mkdir(exist_ok=True)
gerek = [e for e in E if not (KLASOR / dosya_adi(e["ad"])).exists()]

# 1) Eşya sayfalarından görsel dosya adları
gorsel = {}
for i in range(0, len(gerek), 40):
    grup = [e["ad"] for e in gerek[i:i + 40]]
    r = sorgu(action="query", prop="revisions", rvprop="content", rvslots="main", titles="|".join(grup),
              redirects=1).get("query", {})
    ters = {x["to"]: x["from"] for x in r.get("redirects", []) + r.get("normalized", [])}
    for p in r.get("pages", {}).values():
        t = p.get("revisions", [{}])[0].get("slots", {}).get("main", {}).get("*", "")
        m = re.search(r"\|\s*image1?\s*=\s*([^\n|]+)", t)
        if m:
            gorsel[ters.get(p["title"], p["title"])] = m.group(1).strip()
    time.sleep(0.5)

# 2) Dosya adresleri
adres = {}
dosyalar = sorted(set(gorsel.values()))
for i in range(0, len(dosyalar), 45):
    r = sorgu(action="query", titles="|".join("File:" + f for f in dosyalar[i:i + 45]),
              prop="imageinfo", iiprop="url").get("query", {})
    n = {x["to"]: x["from"] for x in r.get("normalized", [])}
    for p in r.get("pages", {}).values():
        if p.get("imageinfo"):
            adres[n.get(p["title"], p["title"])[5:]] = p["imageinfo"][0]["url"]
    time.sleep(0.5)

# 3) İndir, kare 96 px WebP
eksik = []
for e in gerek:
    u = adres.get(gorsel.get(e["ad"], ""))
    b = al(u, ikili=True) if u else None
    if not b:
        eksik.append(e["ad"])
        continue
    im = Image.open(io.BytesIO(b)).convert("RGBA").resize((BOYUT, BOYUT), Image.LANCZOS)
    im.save(KLASOR / dosya_adi(e["ad"]), "WEBP", quality=85, method=6)
    time.sleep(0.2)

for e in E:
    f = KLASOR / dosya_adi(e["ad"])
    if f.exists():
        e["ikon"] = f"esya/{f.name}"
YOL.write_text(json.dumps(v, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print(f"{sum(1 for e in E if e.get('ikon'))}/{len(E)} eşyanın simgesi var; bu çalıştırmada {len(gerek) - len(eksik)} indirildi.")
if eksik:
    print("Simgesi bulunamayan:", ", ".join(eksik))
