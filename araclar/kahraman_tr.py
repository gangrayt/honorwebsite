#!/usr/bin/env python3
"""Kahramanlara resmî sitenin Türkçe metinlerini işler. Kullanım: kahraman_tr.py veri.json tr.json"""
import json, sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
from ortak import UZ, BOLGE, bas  # noqa: E402

d = json.load(open(sys.argv[1], encoding="utf-8"))
tr = json.load(open(sys.argv[2], encoding="utf-8"))
eksik = set()
for h in d["kahraman"]:
    t = tr.get(h["no"])
    if not t:
        print("TR yok", h["ad"]); continue
    for k in ("ozet", "soz", "kimlik", "yer"):
        if t[k]:
            h[k + "_en"] = h.get(k + "_en") or h[k]
            h[k] = " ".join(t[k].split()) if k == "ozet" else bas(t[k])
    h["tur"] = bas(t["tur"])
    if t["bolge"]:
        h["bolge"] = BOLGE.get(t["bolge"], t["bolge"])
    if t["kostum"]:
        h["kostum"] = t["kostum"]
    parcalar = [p.strip() for p in h["uzman"].replace(",", "/").split("/") if p.strip() and p.strip() != "-"]
    for p in parcalar:
        if p not in UZ:
            eksik.add(p)
    h["uzman"] = ", ".join(UZ.get(p, p) for p in parcalar)
if eksik:
    sys.exit("uzmanlık çevirisi yok: " + ", ".join(sorted(eksik)))
json.dump(d, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("tamam")
