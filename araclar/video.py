#!/usr/bin/env python3
"""Kanalın YouTube videolarını video.json'a yazar (Kanal sayfasındaki "Videolar").

Kullanım: python3 araclar/video.py [video.json] [veri.json]

- Kaynak: kanalın herkese açık RSS akışı (son 15 video, API anahtarı gerekmez).
- Eski kayıtlar silinmez; akıştan düşen videolar dosyada kalır. Kanaldan silinen bir video elle çıkarılır.
- Başlıkta ya da açıklamada adı geçen kahramanlar `kahraman` alanına yazılır; sayfa onları kahraman bağlantısı yapar.
"""
import json, pathlib, re, sys, time, urllib.request
import xml.etree.ElementTree as ET

KANAL = "UCEroXG9H6PLvwKZYtjSjTbQ"  # youtube.com/@GANGRAYOUTUBE
AKIS = f"https://www.youtube.com/feeds/videos.xml?channel_id={KANAL}"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "m": "http://search.yahoo.com/mrss/"}

yol = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "video.json")
veri = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "veri.json")
eski = json.loads(yol.read_text(encoding="utf-8")) if yol.exists() else {"video": []}
kayit = {v["id"]: v for v in eski["video"]}
adlar = [h["ad"] for h in json.loads(veri.read_text(encoding="utf-8"))["kahraman"]]

istek = urllib.request.Request(AKIS, headers={"User-Agent": "honorwebsite/1.0"})
kok = ET.fromstring(urllib.request.urlopen(istek, timeout=40).read())


def ozet(metin):
    """Açıklamanın ilk paragrafı; bağlantı ve etiket satırları atılır."""
    for p in (metin or "").split("\n"):
        p = p.strip()
        if p and not p.startswith("#") and "http" not in p and "youtube.com" not in p:
            return p[:240]
    return ""


yeni = 0
for e in kok.findall("a:entry", NS):
    vid = e.find("yt:videoId", NS).text
    baslik = e.find("a:title", NS).text.strip()
    aciklama = (e.find("m:group/m:description", NS).text or "")
    metin = f"{baslik} {aciklama}"
    yeni += vid not in kayit
    kayit[vid] = dict(
        id=vid, tarih=e.find("a:published", NS).text[:10], baslik=baslik, ozet=ozet(aciklama),
        shorts="/shorts/" in e.find("a:link", NS).get("href", ""),
        kahraman=[a for a in adlar if re.search(r"(?<![\w])" + re.escape(a) + r"(?![\w])", metin, re.I)],
    )

liste = sorted(kayit.values(), key=lambda v: v["tarih"], reverse=True)
yol.write_text(json.dumps({"guncel": time.strftime("%Y-%m-%d"), "video": liste}, ensure_ascii=False, indent=1) + "\n",
               encoding="utf-8")
print(f"{len(liste)} video ({yeni} yeni).")
for v in liste:
    print(f" {v['tarih']} {'[Shorts] ' if v['shorts'] else ''}{v['baslik']}  kahraman: {', '.join(v['kahraman']) or '—'}")
