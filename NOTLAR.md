# Geliştirme notları

Bu dosya sitenin nasıl kurulduğunu, verinin nereden geldiğini ve alınan kararları tutar. Yeni bir değişiklikten sonra en alttaki "Geçmiş" bölümüne kayıt eklenir.

## Veri kaynakları

### Resmî site: world.honorofkings.com
- Kahraman listesi: `/zlkdatasys/yuzhouzhan/list/heroList-{en|tr}.json`. Liste `yzzyxl_5891` anahtarı altında. 2026-12-08'de 113 kahraman vardı.
  - Alanlar: `mz_6951` ad, `id_6123` numara, `zy_2816` sınıf, `yxqy_2536` bölge, `ch_1965` unvan. Unvan Türkçe veride de İngilizce.
- Kahraman ayrıntısı: `/zlkdatasys/yuzhouzhan/hero/detail/{en|tr}/<no>.json`.
  - `tc_4252` söz, `js_8921` kısa hikâye, `sf_5061` kimlik, `zzyx_4309` tür, `sg_9187` boy (cm), `zyyx_9786` yer.
  - `yxicon_3188` kare portre (451×484 PNG), `kvmdsb_4635` dikey ana görsel (750×865).
  - `pfjslb_6522[].pfjsbt_8473` kostüm adları. Bu alan bazen düz metin geliyor, kodda kontrol var.
- Listede koridor ve popülerlik yok; yalnız sınıf var.

### Topluluk wiki'si: honor-of-kings.fandom.com
- Sayfa metni: `api.php?action=parse&page=<Sayfa_adı>&prop=wikitext&format=json`.
- `Infobox hero`: `lane` (koridor), uzmanlık, yetenek adları.
- `Infobox item`: `class`, `level`, `effect` (özellik ve pasif), `price`, `recipe`. 2026-12-08'de 132 eşya vardı.
- Eşya simgeleri: `Infobox item` içindeki `image1` dosyası (oyundaki simge, çoğu 87×87 PNG). 2026-12-10'da 132 eşyanın hepsinde vardı.
- Eşya kategorileri: `Physical items`, `Magical items`, `Defense items`, `Movement items`, `Jungling items`, `Roaming items`.
- Seviye kategorileri: `Novice`, `Intermediate`, `Advanced`, `Enchanted items`.
- Sayaçlar: kahraman sayfasındaki "Partners and Counters" bölümü (`Best Partner`, `Strong Against`, `Weak Against` galerileri). 2026-12-10'da yalnız 20 kahramanda dolu; ters yönler sayılınca 69 kahramanda en az bir bilgi çıkıyor. Bazı bağlantılar eski adları kullanıyor (Prince of Lanling → Gao Changgong, Princess Frost → Wang Zhaojun); `sayac.py` içindeki `ESKI` sözlüğü.
- Kahraman sayfalarında eşya dizilimi yok. Resmî kamp API'si (`api-camp.honorofkings.com`) giriş istiyor ("Wrong credential"); tier list siteleri birbirini tutmuyor.
- Metin CC BY-SA lisanslı; kaynak gösterilir. Küçük bir topluluk, bazı değerler hatalı ya da eski olabilir. Örneğin Doomsday için "+40% Physical Attack" yazıyor. Kaynaktaki haliyle bırakıldı.

### camp.honorofkings.com
- Preact uygulaması, API `api-camp.honorofkings.com` (ör. `/api/herowiki/getallherobriefinfo`).
- Eşya verisi oyun girişi istiyor. Bu yüzden eşyaların resmî Türkçe adları alınamadı.

### Resmî haberler: honorofkings.com (Gelişmeler)
- API: `POST https://hok-sg-community.playerinfinite.com/api/gpts.information_feeds_svr.InformationFeedsSvr/GetContentByLabel`. Başlıklar şart, yoksa liste boş döner: `Origin`/`Referer: https://www.honorofkings.com`, `x-areaid: tr`, `x-gameid: 9`, `x-language: tr`, `x-source: pc_web`.
- Gövde: `{"language":["tr"],"gameid":"9","offset":0,"get_num":40,"ext_info_type_list":[0,1,2],"primary_label_id":"565","secondary_label_id":"<etiket>","content_class":0,"third_label_id":0}`.
- Etiketler (`primary 565`): 572 tüm haberler, 573 yama notları (sunucu duyuruları da burada), 575 etkinlikler ("Yeni kahraman: …" haberleri), 600 duyuru.
- Tam metin: `GetContentInfoById`, gövde `{"content_id","gameid":"9","language":"tr"}`; HTML, başında `<style>` var. Listedeki `content_part` yalnız ilk ~500 karakter.
- Metinler resmî Türkçe. Kahraman adları bazen Türkçe: Flowborn = Çağılgan.
- Alınanlar: yeni/gelecek kahraman ve yama/sezon notları. Sunucu bakım duyuruları yalnız tam metinde "Yeni kahraman" geçiyorsa alınır. Hile raporları ve etkinlikler alınmaz (kullanıcının kararı).

## Veriyi yeniden üretmek
1. `python3 araclar/cek.py veri/` → resmî İngilizce kahraman verisi, Fandom kahramanları ve eşyaları, `veri/veri.json` ve `veri/ikon/`.
2. `python3 araclar/cevir.py veri/veri.json` → eşya özellik ve pasiflerini Türkçeye çevirir. İngilizce asıl metin `*_en` alanlarında kalır.
3. `python3 araclar/cek_tr.py veri/tr.json` → resmî Türkçe kahraman listesi ve ayrıntıları.
4. `python3 araclar/kahraman_tr.py veri.json veri/tr.json` → Türkçe hikâye, söz, kimlik, yer, tür, bölge ve kostümleri ekler. Fandom uzmanlıklarını çevirir (`UZ` sözlüğü).
5. `python3 araclar/esya_tr.py veri.json` → eşya Türkçe adı (`ad_tr`, `AD` sözlüğü) ve "ne işe yarar" cümlesi (`ne`).
6. `python3 araclar/sayac.py veri.json` → wiki'deki sayaçlar (`sayac`).
7. `python3 araclar/esya_ikon.py veri.json` → eşya simgeleri `esya/<ad>.webp` (96 px) ve `esya[].ikon`. Simgesi olan eşyayı yeniden indirmez.

Sıra önemli: 4 ve 5, 2'nin çıktısı üzerinde çalışır.

Not: `veri/veri.json` (ham) ile sitedeki `veri.json` biçimi arasındaki dönüşüm (Türkçe sınıf/koridor, WebP ikonlar, `benim`) ilk sürümde elle yapıldı; betiği yok. Yeni kahraman bu yüzden bütün akışla değil `kahraman_ekle.py` ile eklenir.

Ortak yardımcılar (`al`, `wikitext`, `infobox`) ve sözlükler (`UZ`, `BOLGE`, `KORIDOR`, `bas`) `araclar/ortak.py` içinde.

### Gelişmeler ve yeni kahraman
1. `python3 araclar/haber.py` → `haber.json`'da olmayan uygun haberler (metinleri `veri/haber/<id>.txt`) ve rehberde olmayan kahramanlar. 120 günden eski haberlere bakmaz (`HABER_GUN` ile değişir).
2. Haberin metni okunur, `haber.json`'a kayıt yazılır. Bakılıp alınmayan haberin kimliği `atlanan` listesine eklenir, bir daha çıkmaz.
3. `python3 araclar/kahraman_ekle.py veri.json` → yeni kahramanı sitenin biçiminde ekler (resmî TR/EN metin, Fandom koridor/uzmanlık/yetenek, 176 px WebP ikon). Bilinmeyen koridor ya da uzmanlıkta durur; değer `ortak.py`'ye eklenir. Wiki sayfası henüz yoksa koridor ve yetenek boş kalır.
4. `python3 araclar/sayac.py veri.json`.

## haber.json biçimi
- `guncel`: son kontrol tarihi (sayfada "Son kontrol" olarak görünür, her kontrolde güncellenir).
- `haber[]`: `id` (resmî `content_id`), `tarih`, `tur` (`kahraman` | `yama`), `baslik`, `madde[]` (resmî metinden 2–5 kısa, olgusal madde), `kahraman[]` (sitedeki `ad` ile; rehberde yoksa sayfada "Yakında" yazar), `url` (resmî Türkçe haber). Yeniden eskiye sıralı.
- `atlanan[]`: bakılıp alınmayan haber kimlikleri.

## Kanal videoları
- Kanal sayfasındaki "Videolar" `video.json`'dan gelir. Güncellemek: `python3 araclar/video.py` (kullanıcı "videoları güncelle" deyince; zamanlanmış görev yok).
- Kaynak: kanalın RSS akışı `https://www.youtube.com/feeds/videos.xml?channel_id=UCEroXG9H6PLvwKZYtjSjTbQ` (son 15 video, anahtar gerekmez). YouTube akışı tarayıcıdan okunamıyor (CORS), bu yüzden dosyaya yazılır.
- `video.json`: `guncel`, `video[]`: `id, tarih, baslik, ozet` (açıklamanın ilk paragrafı), `shorts`, `kahraman[]` (başlık ya da açıklamada adı geçen kahramanlar). Akıştan düşen eski videolar dosyada kalır; kanaldan silinen video elle çıkarılır.
- Uzun videolar "Videolar" ızgarasında, Shorts'lar altta yana kayan "Shorts" şeridinde dikey kartlarla durur.
- Kartta küçük resim `maxresdefault`, yoksa `mqdefault`. Shorts'ta dikey kapak `oardefault` (1080×1920), yoksa `hqdefault`. Oynatıcı yalnız tıklanınca yüklenir (`youtube-nocookie.com`). Kahraman penceresinde o kahramanın videoları "Kanalda" başlığıyla görünür.

## Gelişmeleri kontrol etmek
Zamanlanmış görev yok; kullanıcı "gelişmeleri kontrol et" deyince yapılır.
1. `git pull --ff-only origin main`.
2. `python3 araclar/haber.py haber.json veri.json`. Yeni haberlerin metni `veri/haber/<id>.txt` dosyalarında.
3. Her yeni haber için karar ver. Yalnız yeni/gelecek kahraman (`tur: kahraman`) ve yama/sezon notları (`tur: yama`) alınır; bakım, hile raporu, etkinlik, kostüm ve espor haberlerinin kimliği `atlanan` listesine yazılır. Alınan haber `haber` listesinin başına eklenir: resmî metinden 2–5 kısa, olgusal madde; metinde olmayan bir şey yazılmaz.
4. Rehberde olmayan kahraman varsa `python3 araclar/kahraman_ekle.py veri.json` ve `python3 araclar/sayac.py veri.json`.
5. `guncel` bugünün tarihi olur; `python3 -m json.tool haber.json` ile biçim kontrol edilir.
6. `python3 -m http.server 8765` açıkken `node araclar/ekran.js /tmp/honor-ekran`; çıkış kodu 0 değilse yayınlanmaz.
7. `NOTLAR.md` Geçmiş satırı, Türkçe commit. Push kullanıcıya sorulur.

## veri.json biçimi
- `kahraman[]`: `no, ad, unvan, sinif[], bolge, yer, soz, ozet, tur, boy, kimlik, kostum[], koridor[], uzman, yetenek[], fandom, ikon, benim` ve `*_en` yedekleri. `benim`, kanalda oynanan kahramanları işaretler; bunlar başlıktaki yelpazede görünür.
- `esya[]`: `ad, ad_tr, ne, kat, sev, fiyat, ozellik, pasif, ozellik_en, pasif_en, tarif[], ikon`. Sayfa simgenin çevresine kategori renginde halka çizer; simge yoksa eski rozet çıkar. `tarif` İngilizce adla tutulur, sayfa Türkçe adı gösterir.

## Kararlar
- Yayın adresi: https://gangrayt.github.io/honorwebsite/ (GitHub deposunun açıklamasında ve README'nin başında da yazıyor).
- Kahraman metinleri resmî Türkçe veriden gelir, çeviri yapılmaz.
- Eşya adları ve açıklamaları benim çevirim. Oyundaki Türkçe adlardan farklı olabilir; sayfanın altında belirtiliyor ve İngilizce ad her kartta küçük yazıyla duruyor.
- Sayfa yalnız açık renkte: kemik rengi zemin, siyah yazı, parlak sarı vurgu.
- Kanalın adının kökeni (Gangra) sayfada anlatılmıyor; kullanıcı istemedi.
- Sosyal bağlantılar `index.html` içindeki `BAGLANTI` listesinden gelir. Kanalın adı GANGRA YOUTUBE; hesaplar: YouTube `@GANGRAYOUTUBE`, Instagram ve TikTok `@gangrayoutube`. Eski `@GANGRAYT` adresi kullanılmaz.
- Her kahramanın kendi adresi var: `#kahraman/<ad>`. Ad küçük harfe çevrilir, harf ve rakam dışındaki her şey `-` olur (ör. `#kahraman/luban-no-7`, `#kahraman/ao-yin`). Video açıklamalarına bu bağlantı konur. Ayrıntı penceresindeki "Bağlantıyı kopyala" düğmesi bunu verir.
- Ayrıntı penceresinde önceki/sonraki (düğme ya da ← →) ızgarada görünen sırayı izler; kahraman süzgeçte yoksa bütün listeyi. `/` tuşu aramaya gider.
- Strateji sayfası (`#strateji`, kahraman için `#strateji/<ad>`; ilk adı "Sayaçlar"dı, eski `#sayaclar` ve `#sayac/<ad>` adresleri yeni adrese yönlenir): güçlü olduğu, zayıf olduğu, iyi anlaştığı; sınıfa göre genel eşya dizilimi (`DIZILIM`), rakipteyse alınabilecek eşyalar (`KARSI`, gerekçeler yalnız verideki değerlere dayanır), kanalda oynananlar için kanal dizilimi (`KANAL`, şimdilik boş, "yakında" yazar). Hepsi `index.html` içinde. Dizilim kahramanın ilk sınıfına göre; Flowborn "Her sınıf" olduğu için ona örnek sınıflar gösterilir.
- Kanal dizilimi eklemek: `KANAL` içine `'Arli':{dizilim:['Boots of Dexterity',...],not:'...'}`. Eşya adları İngilizce (`esya[].ad`).
- Ziyaretçi sayacı: GoatCounter (çerezsiz, ücretsiz). `index.html` sonundaki `GC` sabiti hesap kodudur (boşsa sayaç kapalı); panel `https://<GC>.goatcounter.com`, yalnız kullanıcı görür. Her görünüm ve kahraman penceresi `yol + #adres` olarak ayrı sayılır; yerelde (localhost) sayılmaz. Alt bilgide toplam ziyaretçi sayısı `https://gangra.goatcounter.com/counter/TOTAL.json` adresinden gelir; panelde Settings → "Allow adding visitor counts on your website" açık değilse satır gizli kalır.
- Paylaşım önizlemesi `og.jpg` (1200×630, afişin ortasından kırpıldı). Site adresi değişirse `index.html` başındaki `og:` ve `canonical` adresleri de değişmeli.

## Sayfayı denetlemek
- Yerelde sunucu: `python3 -m http.server 8765`.
- `node araclar/ekran.js [klasör]` masaüstü (1380 px) ve telefon (390 px) ekran görüntüleri alır (`ekran-*.png`). Sayfa hatası, yatay taşma ya da sığmayan sekme varsa 1 koduyla çıkar. Bir kez `cd araclar && npm install` gerekir (`playwright-core`); tarayıcı olarak `~/.cache/ms-playwright` altındaki Chromium kullanılır.

## Geçmiş
- 2026-12-08: İlk sürüm. 113 kahraman ve 132 eşya; arama ve süzgeçler. Eşya özellikleri ve pasifleri Türkçeye çevrildi.
- 2026-12-09: Açık renkli tasarım, GANGRA logosu ve "Kanal hakkında" bölümü. Ardından modern tasarım: cam üst çubuk, hap sekmeler, kahraman yelpazesi, yeni kartlar.
- 2026-12-09: Resmî Türkçe kahraman hikâyeleri ve sözleri, eşyaların Türkçe adları ve "ne işe yarar" satırları.
- 2026-12-09: Site `gangrayt/honorwebsite` deposuna taşındı. Yayın: GitHub Pages, `main` dalı, kök klasör.
- 2026-12-10: Kanal adı ve adresi GANGRA YOUTUBE / `@GANGRAYOUTUBE` olarak düzeltildi; Instagram ve TikTok bağlantıları eklendi. Kahraman bağlantıları (`#kahraman/<ad>`), ayrıntıda önceki/sonraki ve bağlantı kopyalama, `/` ile arama, paylaşım önizlemesi (açıklama, `og:` etiketleri, `og.jpg`).
- 2026-12-10: Sayaçlar sayfası: wiki sayaçları (`araclar/sayac.py`), sınıfa göre eşya dizilimi, karşı eşyalar, kanal dizilimi alanı. Telefonda dört sekme sığsın diye sekmeler içerik genişliğine göre paylaşılıyor.
- 2026-12-10: Gelişmeler: ana sayfada "Son gelişmeler" şeridi, Gelişmeler sekmesi, son 30 günde haberi çıkan kahramanlara "Yeni" rozeti. `haber.json`, `araclar/haber.py`, `araclar/kahraman_ekle.py`, `araclar/ortak.py`. `ekran.js` artık `playwright-core` ile çalışıyor ve sorunda hata koduyla çıkıyor. Kontrol kullanıcı isteyince yapılır; zamanlanmış görev yok.
- 2026-12-10: "Sayaçlar" sekmesinin adı "Strateji" oldu (kullanıcı istedi); adresler `#strateji/<ad>`, eskiler yönleniyor.
- 2026-12-10: Eşyalara oyundaki simgeleri eklendi (wiki, `araclar/esya_ikon.py`): eşya kartları, tarif düğmeleri ve Strateji sayfasındaki dizilimler.
- 2026-12-10: GoatCounter ziyaretçi sayacı eklendi; hesap kodu `gangra`, panel https://gangra.goatcounter.com.
- 2026-12-12: Kanal sayfasına Videolar bölümü (`video.json`, `araclar/video.py`); ilk video Chano 9 Kill MVP. Kahraman penceresinde kanal videoları.
- Not: Claude uygulamasının tarayıcı paneli gizliyken dialog `close` olayı gecikiyor; davranış denetimi görünür bir tarayıcıda (Playwright) yapılmalı.
- 2026-12-14: Kanal sayfasına ikinci uzun video (Marco Polo) ve 8 Shorts. Shorts'lar ayrı, yana kayan dikey şeritte; kahraman penceresinde önce uzun videolar.
