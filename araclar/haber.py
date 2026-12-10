"""Resmî Türkçe haber listesinden yeni kahraman ve yama/sezon haberlerini bulur.

Kullanım: python3 araclar/haber.py [haber.json] [veri.json]

- GUN günden (varsayılan 120, HABER_GUN ile değişir) eski haberlere bakılmaz.
- haber.json'daki "atlanan" listesindeki kimlikler bir daha gösterilmez (bakılıp alınmamaya karar verilenler).

- haber.json'da olmayan uygun haberlerin tam metnini veri/haber/<id>.txt dosyasına yazar.
- Resmî kahraman listesini veri.json ile karşılaştırıp yeni kahramanları raporlar.
- Maddeleri bu betik yazmaz; çıktıyı okuyan kişi (ya da haftalık görev) haber.json'a ekler.
Kaynak ve alınan türler için NOTLAR.md'deki "Gelişmeler" bölümüne bakın.
"""
import html, json, os, pathlib, re, sys, time, urllib.request

API = "https://hok-sg-community.playerinfinite.com/api/gpts.information_feeds_svr.InformationFeedsSvr/"
BASLIK = {"Content-Type": "application/json;charset=utf-8", "Origin": "https://www.honorofkings.com",
          "Referer": "https://www.honorofkings.com/", "x-areaid": "tr", "x-gameid": "9",
          "x-language": "tr", "x-source": "pc_web", "User-Agent": "Mozilla/5.0 (honorwebsite)"}
ETIKET = {"573": "YAMA NOTLARI", "575": "ETKİNLİKLER"}
KAHRAMAN_LISTE = "https://world.honorofkings.com/zlkdatasys/yuzhouzhan/list/heroList-en.json"
HABER_ADRES = ("https://www.honorofkings.com/tr/news-detail.html?from=2&tid=0&sid=572&pid=0"
               "&father_content_id={id}&content_id={id}")

AL = re.compile(r"yama notlar|sezon|kahraman", re.I)
GUN = int(os.environ.get("HABER_GUN", 120))
YENI_KAHRAMAN = re.compile(r"yeni (bir )?kahraman", re.I)


def istek(yol, govde):
    for deneme in range(4):
        try:
            r = urllib.request.Request(API + yol, data=json.dumps(govde).encode(), headers=BASLIK)
            with urllib.request.urlopen(r, timeout=40) as y:
                j = json.loads(y.read())
            if j.get("code") != 0:
                raise RuntimeError(j.get("msg"))
            return j["data"]
        except Exception as e:
            if deneme == 3:
                sys.exit(f"API hatası ({yol}): {e}")
            time.sleep(2 * (deneme + 1))


def liste(etiket, adet=40):
    return istek("GetContentByLabel", {"language": ["tr"], "gameid": "9", "offset": 0, "get_num": adet,
                                       "ext_info_type_list": [0, 1, 2], "primary_label_id": "565",
                                       "secondary_label_id": etiket, "content_class": 0, "third_label_id": 0}
                 ).get("info_content", [])


def metin(icerik_id):
    d = istek("GetContentInfoById", {"content_id": icerik_id, "gameid": "9", "language": "tr"})
    t = d.get("content") or d.get("content_part") or ""
    t = re.sub(r"<(style|script)[^>]*>.*?</\1>", " ", t, flags=re.I | re.S)
    t = re.sub(r"<(br|/p|/div|/li|/h\d)[^>]*>", "\n", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", " ", t))
    t = re.sub(r"[ \t ]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t).strip()


def main():
    haber_yol = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "haber.json")
    veri_yol = pathlib.Path(sys.argv[2] if len(sys.argv) > 2 else "veri.json")
    eski = json.loads(haber_yol.read_text(encoding="utf-8")) if haber_yol.exists() else {"haber": []}
    bilinen = {h["id"] for h in eski["haber"]} | set(eski.get("atlanan", []))
    klasor = pathlib.Path("veri/haber")
    klasor.mkdir(parents=True, exist_ok=True)

    yeni, gorulen = [], set()
    for etiket in ETIKET:
        for x in liste(etiket):
            i = x["content_id"]
            if i in gorulen or i in bilinen:
                continue
            gorulen.add(i)
            if time.time() - int(x["pub_timestamp"]) > GUN * 86400:
                continue
            baslik = x["title"].strip()
            if baslik.lower().startswith("hile"):
                continue
            sunucu = baslik.lower().startswith("sunucu güncelleme")
            if not sunucu and not AL.search(baslik):
                continue
            t = metin(i)
            if sunucu and not YENI_KAHRAMAN.search(t):
                continue
            (klasor / f"{i}.txt").write_text(t, encoding="utf-8")
            yeni.append(dict(id=i, tarih=time.strftime("%Y-%m-%d", time.gmtime(int(x["pub_timestamp"]))),
                             baslik=baslik, url=HABER_ADRES.format(id=i), dosya=str(klasor / f"{i}.txt"),
                             yeni_kahraman_geciyor=bool(YENI_KAHRAMAN.search(t))))
            time.sleep(0.3)

    r = urllib.request.Request(KAHRAMAN_LISTE, headers={"User-Agent": "honorwebsite/1.0"})
    resmi = json.loads(urllib.request.urlopen(r, timeout=40).read())["yzzyxl_5891"]
    var = {h["no"] for h in json.loads(veri_yol.read_text(encoding="utf-8"))["kahraman"]}
    eksik = [dict(no=h["id_6123"], ad=h["mz_6951"]) for h in resmi if h["id_6123"] not in var]

    yeni.sort(key=lambda h: h["tarih"], reverse=True)
    print(json.dumps({"yeni_haber": yeni, "rehberde_olmayan_kahraman": eksik,
                      "resmi_kahraman_sayisi": len(resmi)}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
