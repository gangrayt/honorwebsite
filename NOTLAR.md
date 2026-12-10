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
- Eşya kategorileri: `Physical items`, `Magical items`, `Defense items`, `Movement items`, `Jungling items`, `Roaming items`.
- Seviye kategorileri: `Novice`, `Intermediate`, `Advanced`, `Enchanted items`.
- Sayaçlar: kahraman sayfasındaki "Partners and Counters" bölümü (`Best Partner`, `Strong Against`, `Weak Against` galerileri). 2026-12-10'da yalnız 20 kahramanda dolu; ters yönler sayılınca 69 kahramanda en az bir bilgi çıkıyor. Bazı bağlantılar eski adları kullanıyor (Prince of Lanling → Gao Changgong, Princess Frost → Wang Zhaojun); `sayac.py` içindeki `ESKI` sözlüğü.
- Kahraman sayfalarında eşya dizilimi yok. Resmî kamp API'si (`api-camp.honorofkings.com`) giriş istiyor ("Wrong credential"); tier list siteleri birbirini tutmuyor.
- Metin CC BY-SA lisanslı; kaynak gösterilir. Küçük bir topluluk, bazı değerler hatalı ya da eski olabilir. Örneğin Doomsday için "+40% Physical Attack" yazıyor. Kaynaktaki haliyle bırakıldı.

### camp.honorofkings.com
- Preact uygulaması, API `api-camp.honorofkings.com` (ör. `/api/herowiki/getallherobriefinfo`).
- Eşya verisi oyun girişi istiyor. Bu yüzden eşyaların resmî Türkçe adları alınamadı.

## Veriyi yeniden üretmek
1. `python3 araclar/cek.py veri/` → resmî İngilizce kahraman verisi, Fandom kahramanları ve eşyaları, `veri/veri.json` ve `veri/ikon/`.
2. `python3 araclar/cevir.py veri/veri.json` → eşya özellik ve pasiflerini Türkçeye çevirir. İngilizce asıl metin `*_en` alanlarında kalır.
3. `python3 araclar/cek_tr.py veri/tr.json` → resmî Türkçe kahraman listesi ve ayrıntıları.
4. `python3 araclar/kahraman_tr.py veri.json veri/tr.json` → Türkçe hikâye, söz, kimlik, yer, tür, bölge ve kostümleri ekler. Fandom uzmanlıklarını çevirir (`UZ` sözlüğü).
5. `python3 araclar/esya_tr.py veri.json` → eşya Türkçe adı (`ad_tr`, `AD` sözlüğü) ve "ne işe yarar" cümlesi (`ne`).
6. `python3 araclar/sayac.py veri.json` → wiki'deki sayaçlar (`sayac`).

Sıra önemli: 4 ve 5, 2'nin çıktısı üzerinde çalışır.

## veri.json biçimi
- `kahraman[]`: `no, ad, unvan, sinif[], bolge, yer, soz, ozet, tur, boy, kimlik, kostum[], koridor[], uzman, yetenek[], fandom, ikon, benim` ve `*_en` yedekleri. `benim`, kanalda oynanan kahramanları işaretler; bunlar başlıktaki yelpazede görünür.
- `esya[]`: `ad, ad_tr, ne, kat, sev, fiyat, ozellik, pasif, ozellik_en, pasif_en, tarif[]`. `tarif` İngilizce adla tutulur, sayfa Türkçe adı gösterir.

## Kararlar
- Kahraman metinleri resmî Türkçe veriden gelir, çeviri yapılmaz.
- Eşya adları ve açıklamaları benim çevirim. Oyundaki Türkçe adlardan farklı olabilir; sayfanın altında belirtiliyor ve İngilizce ad her kartta küçük yazıyla duruyor.
- Sayfa yalnız açık renkte: kemik rengi zemin, siyah yazı, parlak sarı vurgu.
- Kanalın adının kökeni (Gangra) sayfada anlatılmıyor; kullanıcı istemedi.
- Sosyal bağlantılar `index.html` içindeki `BAGLANTI` listesinden gelir. Kanalın adı GANGRA YOUTUBE; hesaplar: YouTube `@GANGRAYOUTUBE`, Instagram ve TikTok `@gangrayoutube`. Eski `@GANGRAYT` adresi kullanılmaz.
- Her kahramanın kendi adresi var: `#kahraman/<ad>`. Ad küçük harfe çevrilir, harf ve rakam dışındaki her şey `-` olur (ör. `#kahraman/luban-no-7`, `#kahraman/ao-yin`). Video açıklamalarına bu bağlantı konur. Ayrıntı penceresindeki "Bağlantıyı kopyala" düğmesi bunu verir.
- Ayrıntı penceresinde önceki/sonraki (düğme ya da ← →) ızgarada görünen sırayı izler; kahraman süzgeçte yoksa bütün listeyi. `/` tuşu aramaya gider.
- Sayaçlar sayfası (`#sayaclar`, kahraman için `#sayac/<ad>`): güçlü olduğu, zayıf olduğu, iyi anlaştığı; sınıfa göre genel eşya dizilimi (`DIZILIM`), rakipteyse alınabilecek eşyalar (`KARSI`, gerekçeler yalnız verideki değerlere dayanır), kanalda oynananlar için kanal dizilimi (`KANAL`, şimdilik boş, "yakında" yazar). Hepsi `index.html` içinde. Dizilim kahramanın ilk sınıfına göre; Flowborn "Her sınıf" olduğu için ona örnek sınıflar gösterilir.
- Kanal dizilimi eklemek: `KANAL` içine `'Arli':{dizilim:['Boots of Dexterity',...],not:'...'}`. Eşya adları İngilizce (`esya[].ad`).
- Paylaşım önizlemesi `og.jpg` (1200×630, afişin ortasından kırpıldı). Site adresi değişirse `index.html` başındaki `og:` ve `canonical` adresleri de değişmeli.

## Sayfayı denetlemek
- Yerelde sunucu: `python3 -m http.server 8765`.
- `node araclar/ekran.js` masaüstü (1380 px) ve telefon (390 px) ekran görüntüleri alır. Sayfa hatalarını ve yatay taşmayı (`scrollWidth`) yazdırır. Playwright gerekir.

## Geçmiş
- 2026-12-08: İlk sürüm. 113 kahraman ve 132 eşya; arama ve süzgeçler. Eşya özellikleri ve pasifleri Türkçeye çevrildi.
- 2026-12-09: Açık renkli tasarım, GANGRA logosu ve "Kanal hakkında" bölümü. Ardından modern tasarım: cam üst çubuk, hap sekmeler, kahraman yelpazesi, yeni kartlar.
- 2026-12-09: Resmî Türkçe kahraman hikâyeleri ve sözleri, eşyaların Türkçe adları ve "ne işe yarar" satırları.
- 2026-12-09: Site `gangrayt/honorwebsite` deposuna taşındı. Yayın: GitHub Pages, `main` dalı, kök klasör.
- 2026-12-10: Kanal adı ve adresi GANGRA YOUTUBE / `@GANGRAYOUTUBE` olarak düzeltildi; Instagram ve TikTok bağlantıları eklendi. Kahraman bağlantıları (`#kahraman/<ad>`), ayrıntıda önceki/sonraki ve bağlantı kopyalama, `/` ile arama, paylaşım önizlemesi (açıklama, `og:` etiketleri, `og.jpg`).
- 2026-12-10: Sayaçlar sayfası: wiki sayaçları (`araclar/sayac.py`), sınıfa göre eşya dizilimi, karşı eşyalar, kanal dizilimi alanı. Telefonda dört sekme sığsın diye sekmeler içerik genişliğine göre paylaşılıyor.
- Not: Claude uygulamasının tarayıcı paneli gizliyken dialog `close` olayı gecikiyor; davranış denetimi görünür bir tarayıcıda (Playwright) yapılmalı.
