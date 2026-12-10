#!/usr/bin/env python3
"""Honor of Kings verisini çeker: resmî site (kahramanlar) + Fandom (eşyalar, kahraman koridoru/yetenek adları)."""
import json, pathlib, re, sys, time, urllib.parse, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent))

OUT = pathlib.Path(sys.argv[1])
(OUT / "ikon").mkdir(parents=True, exist_ok=True)
RESMI = "https://world.honorofkings.com"
FANDOM = "https://honor-of-kings.fandom.com/api.php"
UA = {"User-Agent": "honorwebsite/1.0"}


from ortak import al, wikitext, infobox  # noqa: E402


# ---------------- kahramanlar (resmî)
liste = al(f"{RESMI}/zlkdatasys/yuzhouzhan/list/heroList-en.json")["yzzyxl_5891"]
kahramanlar = []
for h in liste:
    no = h["id_6123"]
    d = al(f"{RESMI}/zlkdatasys/yuzhouzhan/hero/detail/en/{no}.json") or {}
    ikon = d.get("yxicon_3188") or ""
    if ikon:
        b = al(RESMI + ikon, ikili=True)
        if b:
            (OUT / "ikon" / f"{no}{pathlib.Path(ikon).suffix.lower()}").write_bytes(b)
    kahramanlar.append(dict(
        no=no, ad=h["mz_6951"], unvan=h["ch_1965"], sinif=h["zy_2816"], bolge=h["yxqy_2536"],
        yer=d.get("zyyx_9786", ""), soz=d.get("tc_4252", ""), ozet=d.get("js_8921", ""),
        tur=d.get("zzyx_4309", ""), boy=d.get("sg_9187", ""), kimlik=d.get("sf_5061", ""),
        ikon_ext=pathlib.Path(ikon).suffix.lower() if ikon else "",
        kostumler=[k.get("pfjsbt_8473", "") for k in (d.get("pfjslb_6522") or []) if isinstance(k, dict) and k.get("pfjsbt_8473")],
    ))
    time.sleep(0.2)
print("kahraman", len(kahramanlar))

# ---------------- Fandom: kahraman koridor/uzmanlık/yetenek
uye = al(f"{FANDOM}?action=query&list=categorymembers&cmtitle=Category:Heroes&cmlimit=500&format=json")
fandom_adlar = {x["title"].lower(): x["title"] for x in (uye or {}).get("query", {}).get("categorymembers", [])}
for k in kahramanlar:
    aday = k["ad"].title().replace("'S", "'s")
    sayfa = fandom_adlar.get(k["ad"].lower()) or aday
    ib = infobox(wikitext(sayfa))
    k["fandom_sayfa"] = sayfa if ib else ""
    for a in ("lane", "focus", "specialty", "skills"):
        k[a] = ib.get(a, "")
    time.sleep(0.2)

# ---------------- eşyalar (Fandom)
kat = {"Physical_items": "Fiziksel", "Magical_items": "Büyü", "Defense_items": "Savunma",
       "Movement_items": "Ayakkabı", "Jungling_items": "Orman", "Roaming_items": "Gezici"}
seviye = {}
for c in ("Novice_items", "Intermediate_items", "Advanced_items", "Enchanted_items"):
    d = al(f"{FANDOM}?action=query&list=categorymembers&cmtitle=Category:{c}&cmlimit=500&format=json")
    for x in d["query"]["categorymembers"]:
        seviye.setdefault(x["title"], c.split("_")[0])
esyalar = []
for c, tr in kat.items():
    d = al(f"{FANDOM}?action=query&list=categorymembers&cmtitle=Category:{c}&cmlimit=500&format=json")
    for x in d["query"]["categorymembers"]:
        ad = x["title"]
        if ad == "Equipment":
            continue
        ib = infobox(wikitext(ad))
        esyalar.append(dict(ad=ad, kategori=tr, seviye=ib.get("level", "") or seviye.get(ad, ""),
                            sinif=ib.get("class", ""), etki=ib.get("effect", ""), fiyat=ib.get("price", ""),
                            tarif=ib.get("recipe", "")))
        time.sleep(0.2)
print("esya", len(esyalar))

json.dump(dict(kahramanlar=kahramanlar, esyalar=esyalar, tarih=time.strftime("%Y-%m-%d"),
               kaynak=dict(kahraman=f"{RESMI}/zlkdatasys/yuzhouzhan/list/heroList-en.json",
                           esya="honor-of-kings.fandom.com (Infobox item)")),
          open(OUT / "veri.json", "w"), ensure_ascii=False, indent=1)
