# Honor of Kings rehberi

**Site:** https://gangrayt.github.io/honorwebsite/

GANGRA YOUTUBE ([YouTube](https://www.youtube.com/@GANGRAYOUTUBE), [Instagram](https://www.instagram.com/gangrayoutube/), [TikTok](https://www.tiktok.com/@gangrayoutube)) kanalının Türkçe başvuru sayfası.

Honor of Kings için Türkçe kahraman ve eşya rehberi: 113 kahraman (sınıf, koridor, bölge, yetenek adları, kostümler, hikâye) ve 132 eşya (fiyat, Türkçe özellik ve pasif açıklamaları, tarif). Strateji sayfasında kahramanların güçlü ve zayıf olduğu kahramanlar, sınıfa göre eşya önerileri ve karşı eşyalar. Gelişmeler sayfası yeni kahramanları ve yama notlarını resmî Türkçe duyurulardan özetler. Tek sayfalık statik site; GitHub Pages ile yayınlanır.

## Dosyalar
| Yol | İçerik |
|---|---|
| `index.html` | Sayfa (arama, süzgeçler, kahraman ayrıntısı) |
| `veri.json` | Kahraman ve eşya verisi |
| `video.json` | Kanal sayfasındaki videolar |
| `haber.json` | Gelişmeler: yeni kahraman ve yama haberlerinin özetleri |
| `ikon/` | Kahraman portreleri (176 piksel, WebP) |
| `esya/` | Eşya simgeleri (96 piksel, WebP; topluluk wiki'sinden) |
| `banner.webp`, `profil.webp` | Kanalın afişi ve simgesi (kanalın kendi görsellerinden) |
| `og.jpg` | Bağlantı paylaşılınca görünen önizleme görseli (afişten) |
| `araclar/cek.py` | Veriyi kaynaklardan çeker |
| `araclar/cevir.py` | Eşya özelliklerini ve pasiflerini Türkçeye çevirir |
| `araclar/cek_tr.py`, `kahraman_tr.py`, `esya_tr.py` | Resmî Türkçe kahraman metinleri, eşya Türkçe adları ve açıklamaları |
| `araclar/video.py` | Kanalın videolarını `video.json`'a yazar |
| `araclar/haber.py` | Resmî Türkçe haberlerde yeni kahraman ve yama notu arar |
| `araclar/kahraman_ekle.py` | Oyuna yeni gelen kahramanı `veri.json`'a ekler |
| `araclar/ortak.py` | Betiklerin ortak yardımcıları ve sözlükleri |
| `araclar/esya_ikon.py` | Eşya simgelerini wiki'den indirir |
| `araclar/sayac.py` | Wiki'deki kahraman sayaçlarını `veri.json`'a ekler |
| `araclar/ekran.js` | Ekran görüntüsüyle görünüm denetimi |
| `NOTLAR.md` | Veri alanları, betiklerin sırası ve kararlar |

## Bağlantı eklemek
"Kanal hakkında" bölümündeki bağlantılar `index.html` içindeki `BAGLANTI` listesinden gelir. Yeni bir sosyal medya hesabı için bu listeye bir satır eklenir.

## Kaynaklar
- Gelişmeler: resmî Türkçe haberler, [honorofkings.com/tr](https://www.honorofkings.com/tr/news-list.html).
- Kahraman bilgileri ve görseller: Honor of Kings'in resmî sitesi, [world.honorofkings.com](https://world.honorofkings.com/ipworld/en/champion.html). Görseller oyunun yapımcısına (TiMi / Level Infinite) aittir.
- Koridor, uzmanlık, yetenek adları, eşyalar ve eşya simgeleri: [Honor of Kings Fandom wiki](https://honor-of-kings.fandom.com/), CC BY-SA lisanslı. Eşya metinleri bu wiki'den çevrildi.
- Veriler 2026-12-08'de çekildi. Wiki'deki değerler yamalarla eskiyebilir.

Bu site oyunun yapımcısıyla bağlantılı değildir; hayran yapımıdır.
