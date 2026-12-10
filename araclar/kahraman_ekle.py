#!/usr/bin/env python3
"""Resmî listede olup veri.json'da olmayan kahramanları sitenin kayıt biçiminde ekler.

Kullanım: python3 araclar/kahraman_ekle.py veri.json [ikon_klasörü]

- Metinler resmî sitenin Türkçe ve İngilizce verisinden, koridor/uzmanlık/yetenek adları Fandom'dan gelir.
- Wiki sayfası henüz yoksa koridor, uzmanlık ve yetenek boş kalır; sonraki çalıştırmalar bunları doldurmaz,
  gerekirse kahraman veri.json'dan silinip betik yeniden çalıştırılır.
- Bilinmeyen bir koridor ya da uzmanlık çıkarsa hiçbir şey yazmadan durur; değer ortak.py'ye eklenir.
- Ardından sayaçlar için: python3 araclar/sayac.py veri.json
"""
import io, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from ortak import RESMI, al, wikitext, infobox, UZ, BOLGE, KORIDOR, bas  # noqa: E402
from PIL import Image  # noqa: E402

YOL = pathlib.Path(sys.argv[1])
IKON = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else YOL.parent / "ikon"
R = f"{RESMI}/zlkdatasys/yuzhouzhan"

v = json.loads(YOL.read_text(encoding="utf-8"))
var = {h["no"] for h in v["kahraman"]}
en_liste = al(f"{R}/list/heroList-en.json")["yzzyxl_5891"]
tr_liste = {h["id_6123"]: h for h in al(f"{R}/list/heroList-tr.json")["yzzyxl_5891"]}
yeniler = [h for h in en_liste if h["id_6123"] not in var]
if not yeniler:
    print("Yeni kahraman yok.")
    sys.exit(0)


def bol(s, ayrac="/"):
    return [p.strip() for p in (s or "").split(ayrac) if p.strip() and p.strip() != "-"]


eklenen, eksik = [], set()
for e in yeniler:
    no = e["id_6123"]
    en = al(f"{R}/hero/detail/en/{no}.json") or {}
    tr = al(f"{R}/hero/detail/tr/{no}.json") or {}
    t = tr_liste.get(no, {})

    # Ad: Fandom'daki sayfa adı (doğru büyük/küçük harf), yoksa resmî adın baş harfleri büyük hali.
    aday = e["mz_6951"].title().replace("'S", "'s")
    ib, fandom = {}, ""
    for sayfa in dict.fromkeys([aday, e["mz_6951"].capitalize()]):
        ib = infobox(wikitext(sayfa))
        if ib:
            fandom = sayfa
            break

    koridor = []
    for k in bol(ib.get("lane", "")):
        if k not in KORIDOR:
            eksik.add(f"koridor: {k}")
        koridor.append(KORIDOR.get(k, k))
    uz = bol((ib.get("specialty") or ib.get("focus") or "").replace(",", "/"))
    eksik |= {f"uzmanlık: {p}" for p in uz if p not in UZ}

    kostum = [k.get("pfjsbt_8473", "") for k in (tr.get("pfjslb_6522") or en.get("pfjslb_6522") or [])
              if isinstance(k, dict) and k.get("pfjsbt_8473")]
    ikon_yol = en.get("yxicon_3188") or tr.get("yxicon_3188") or ""
    ikon = ""
    if ikon_yol:
        b = al(RESMI + ikon_yol, ikili=True)
        if b:
            im = Image.open(io.BytesIO(b)).convert("RGBA")
            im = im.resize((176, round(im.height * 176 / im.width)), Image.LANCZOS)
            IKON.mkdir(parents=True, exist_ok=True)
            im.save(IKON / f"{no}.webp", "WEBP", quality=82, method=6)
            ikon = f"ikon/{no}.webp"

    h = dict(
        no=no, ad=fandom or aday, unvan=e.get("ch_1965", ""),
        sinif=[bas(s) for s in bol(t.get("zy_2816") or "")],
        bolge=BOLGE.get(t.get("yxqy_2536", ""), t.get("yxqy_2536", "")) or "—",
        yer=bas(tr.get("zyyx_9786") or t.get("zyyx_9786", "")),
        soz=bas(tr.get("tc_4252", "")), ozet=" ".join((tr.get("js_8921") or "").split()),
        tur=bas(tr.get("zzyx_4309", "")), boy=en.get("sg_9187", ""), kimlik=bas(tr.get("sf_5061", "")),
        kostum=kostum, koridor=koridor, uzman=", ".join(UZ.get(p, p) for p in uz),
        yetenek=bol(ib.get("skills", ""), ","), fandom=fandom, ikon=ikon, benim=False,
        ozet_en=en.get("js_8921", ""), soz_en=en.get("tc_4252", ""),
        kimlik_en=en.get("sf_5061", ""), yer_en=en.get("zyyx_9786", ""),
        sayac={"guclu": [], "zayif": [], "ortak": []},
    )
    eklenen.append(h)

if eksik:
    sys.exit("Sözlükte olmayan değerler (araclar/ortak.py'ye ekleyin): " + ", ".join(sorted(eksik)))
v["kahraman"].extend(eklenen)
YOL.write_text(json.dumps(v, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
for h in eklenen:
    print(f"Eklendi: {h['ad']} ({h['no']}) · {', '.join(h['sinif'])} · koridor: {', '.join(h['koridor']) or '—'}"
          f" · wiki: {h['fandom'] or 'yok'}")
