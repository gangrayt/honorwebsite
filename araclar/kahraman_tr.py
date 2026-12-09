#!/usr/bin/env python3
"""Kahramanlara resmî sitenin Türkçe metinlerini işler. Kullanım: kahraman_tr.py veri.json tr.json"""
import json, sys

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


def bas(s):
    s = (s or "").strip()
    if s in ("-", "？", "?"):
        return ""
    ilk = {"i": "İ", "ı": "I"}.get(s[:1], s[:1].upper())
    return ilk + s[1:]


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
