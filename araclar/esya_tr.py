#!/usr/bin/env python3
"""Eşyalara Türkçe ad (çeviri) ve 'ne işe yarar' cümlesi ekler. Kullanım: esya_tr.py veri.json"""
import json, re, sys

AD = {
 "Axe of Torment": "Azap Baltası", "Bloodsoul": "Kan Ruhu", "Bloodweeper": "Kan Ağlatan", "Cloud Piercer": "Bulut Delen",
 "Dagger": "Hançer", "Daybreaker": "Şafak Kıran", "Deepfrost Siege": "Derin Ayaz Kuşatması", "Demonsbane": "İblis Belası",
 "Destiny": "Kader", "Doomsday": "Kıyamet Günü", "Dreamforged - Skypiercer": "Düş Dövmesi - Gök Delen",
 "Dreamforged - Tempest": "Düş Dövmesi - Fırtına", "Eternity Blade": "Sonsuzluk Kılıcı", "Iron Sword": "Demir Kılıç",
 "Ironbrand": "Demir Damga", "Lance of Swiftness": "Çeviklik Mızrağı", "Master Sword": "Usta Kılıcı", "Meteor": "Meteor",
 "Mortal Punisher": "Ölümcül Cezalandırıcı", "Pugilist's Gauntlet": "Dövüşçü Eldiveni", "Pure Sky": "Saf Gök",
 "Raging Claw": "Öfkeli Pençe", "Runic Blade": "Runik Kılıç", "Shadow Ripper": "Gölge Yırtan", "Siege Breaker": "Kuşatma Kıran",
 "Sky Dome": "Gök Kubbe", "Sparkforged Dagger": "Kıvılcım Dövmesi Hançer", "Starbreaker": "Yıldız Kıran", "Storm Sword": "Fırtına Kılıcı",
 "Sunchaser": "Güneş Kovalayan", "Sunglow Striker": "Gün Işığı Vurucusu", "Sunpool": "Güneş Havuzu", "Swiftstrike Lance": "Çevik Vuruş Mızrağı",
 "Thunderclap Brand": "Gök Gürültüsü Damgası", "Twinblades of Destruction": "Yıkımın İkiz Kılıçları", "Vampiric Scythe": "Vampir Tırpanı",
 "Alchemist's Amulet": "Simyacı Muskası", "Ardent Dominator": "Ateşli Hükümdar", "Augur's Word": "Kâhinin Sözü",
 "Blood Clan's Grimoire": "Kan Klanının Büyü Kitabı", "Breakthrough Robe": "Atılım Cüppesi", "Evolution Crystal": "Evrim Kristali",
 "Frozen Breath": "Donmuş Nefes", "Golden Blade": "Altın Kılıç", "Grand Staff": "Büyük Asa", "Holy Grail": "Kutsal Kâse",
 "Insatiable Tome": "Doymak Bilmez Kitap", "Mask of Agony": "Işkence Maskesi", "Moon Goddess": "Ay Tanrıçası", "Mystic Page": "Gizemli Sayfa",
 "Nebulon Wood": "Nebula Ağacı", "Plume of Enchantment": "Büyü Tüyü", "Primal Scepter": "İlkel Asa", "Primordial Crystal": "Kadim Kristal",
 "Sage's Codex": "Bilgenin Kitabı", "Savant's Wrath": "Bilginin Gazabı", "Scepter of Reverberation": "Yankı Asası", "Shattered Grail": "Kırık Kâse",
 "Sparkling Sapphire": "Parlayan Safir", "Spell Tome": "Büyü Kitabı", "Splendor": "İhtişam", "Staves of Sorcery": "Büyücülük Asaları",
 "Stone of Sorcery": "Büyücülük Taşı", "Sword of Glory": "Şan Kılıcı", "Tome of Wisdom": "Bilgelik Kitabı", "Twilight Stream": "Alacakaranlık Deresi",
 "Venomous Staff": "Zehirli Asa", "Void Staff": "Boşluk Asası", "Anti-magic Cloak": "Büyü Karşıtı Pelerin", "Belt of Might": "Kudret Kemeri",
 "Blazing Cape": "Alevli Pelerin", "Blood Rage": "Kan Öfkesi", "Cape of Radiance": "Işıltı Pelerini", "Clandestine Cape": "Gizli Pelerin",
 "Cloth Jerkin": "Kumaş Yelek", "Cuirass of Savagery": "Vahşet Zırhı", "Cuirass of Swiftness": "Çeviklik Zırhı",
 "Darknight Breastplate": "Karagece Göğüslüğü", "Dawnlight": "Şafak Işığı", "Dragon's Rage": "Ejderha Öfkesi", "Energy Core": "Enerji Çekirdeği",
 "Eye of the Phoenix": "Anka Gözü", "Frigid Charge": "Buz Hücumu", "Frosthold Targe": "Ayaz Kalkanı", "Frostscar's Embrace": "Ayaz İzinin Kucağı",
 "Glacial Buckler": "Buzul Kalkanı", "Longnight Guardian": "Uzun Gece Muhafızı", "Nettle Gauntlet": "Isırgan Eldiveni",
 "Ominous Premonition": "Uğursuz Önsezi", "Overlord's Platemail": "Hükümdar Zırhı", "Pearl of Origin": "Köken İncisi", "Phantom": "Hayalet",
 "Protector's Cuirass": "Koruyucu Zırhı", "Resilient Agate": "Dayanıklı Akik", "Revitalizing Crystal": "Canlandıran Kristal",
 "Sage's Sanctuary": "Bilgenin Sığınağı", "Scale Blade": "Pul Kılıç", "Spikemail": "Dikenli Zırh", "Stone of All Creation": "Yaradılış Taşı",
 "Succubus Cloak": "Sukubus Pelerini", "Winter": "Kış", "Boots of Deftness": "Ustalık Çizmesi", "Boots of Dexterity": "Beceri Çizmesi",
 "Boots of Fortitude": "Metanet Çizmesi", "Boots of Resistance": "Direnç Çizmesi", "Boots of the Arcane": "Gizem Çizmesi",
 "Boots of Tranquility": "Sükûnet Çizmesi", "Lightfoot Shoes": "Hafif Adım Ayakkabısı", "Giant's Grip": "Dev Pençesi",
 "Guerrilla Machete": "Gerilla Palası", "Hunting Knife": "Av Bıçağı", "Patrol Axe": "Devriye Baltası", "Rapacious Bite": "Açgözlü Isırık",
 "Relentless Blade": "Amansız Kılıç", "Runeblade": "Run Kılıcı", "Crimson Shadow": "Kızıl Gölge", "Guardian": "Muhafız",
 "Knowledge Gem": "Bilgi Taşı", "Mirror of Radiance": "Işıltı Aynası", "Stormchaser": "Fırtına Kovalayan",
}
EK = {"HowI": "Uluma", "Howl": "Uluma", "Radiance": "Işıltı", "Redemption": "Kurtuluş", "Starspring": "Yıldız Pınarı"}
AD["Mask of Agony"] = "İşkence Maskesi"


def tr_ad(ad):
    if ad in AD:
        return AD[ad]
    m = re.match(r"^(Crimson Shadow|Guardian|Stormchaser|Stomchaser) - (\w+)$", ad)
    if m:
        kok = {"Stomchaser": "Stormchaser"}.get(m[1], m[1])
        return f"{AD[kok]} - {EK[m[2]]}"
    return None


def ne_ise(e):
    oz = " ".join(e["ozellik"]).lower()
    pa = " ".join(e["pasif"]).lower()
    has = lambda *k: any(x in oz for x in k)
    kat, sev = e["kat"], e["sev"]
    if sev == 4:
        return "Gezici eşyasının yükseltilmiş biçimi; destek oynayan kahraman takıma bu yetenekle yardım eder."
    if kat == "Gezici":
        return "Destek (gezici) oynayan kahramanlar için. Koridorda altın paylaşmadan gelir sağlar; sonra yükseltilir."
    if kat == "Orman":
        return "Ormanda canavar kesen kahramanlar için. Canavarlara karşı güç verir, ormanda hızlı gelişmeyi sağlar."
    if kat == "Ayakkabı":
        ad, ama = [], []
        if has("saldırı hızı"): ad.append("saldırı hızı"); ama.append("temel saldırıyla vuranlar için")
        if has("büyü savunması"): ad.append("büyü savunması"); ama.append("büyücülere karşı")
        if has("fiziksel savunma"): ad.append("fiziksel savunma"); ama.append("fiziksel hasar verenlere karşı")
        if has("bekleme süresi"): ad.append("bekleme süresi azaltma"); ama.append("yetenekleri sık kullananlar için")
        if has("maksimum can"): ad.append("can"); ama.append("dayanıklılık isteyenler için")
        if has("mana"): ad.append("mana yenilenmesi"); ama.append("manası çabuk biten büyücüler için")
        if "pierce" in " ".join(e.get("pasif_en", [])).lower(): ad.append("delme"); ama.append("savunması yüksek rakiplere karşı")
        if not ad:
            return "Hareket hızı verir; ilk alınan ayakkabıdır, sonra yükseltilir."
        return "Hareket hızı ve " + ", ".join(ad) + " verir; " + ", ".join(ama) + "."
    if sev == 1:
        return "Başlangıç parçası; ucuzdur ve daha büyük eşyaların tarifine girer."
    if kat == "Fiziksel":
        if has("kritik") or (has("saldırı hızı") and not has("can çalma")):
            return "Temel saldırıyla hasar veren kahramanlar için; özellikle nişancılar."
        if has("can çalma"):
            return "Fiziksel can çalma verir; vurdukça can kazanarak savaşta ayakta kalmayı sağlar."
        if "delme" in pa:
            return "Fiziksel delme verir; zırhı yüksek rakiplere karşı fiziksel hasarı artırır."
        if has("can") and has("bekleme süresi"):
            return "Hem hasar hem dayanıklılık isteyen dövüşçüler için; yetenekleri de sık kullanmayı sağlar."
        if has("bekleme süresi"):
            return "Yeteneklerini sık kullanan fiziksel kahramanlar için (dövüşçü, suikastçı)."
        if has("can"):
            return "Fiziksel saldırının yanında can verir; ön safta savaşan dövüşçüler için."
        return "Fiziksel saldırıyı artırır; fiziksel hasar veren kahramanlar için."
    if kat == "Büyü":
        if has("can çalma"):
            return "Büyü can çalma verir; yetenekle hasar verdikçe can kazanmayı sağlar."
        if has("mana"):
            return "Mana sorunu yaşayan büyücüler için; manayı artırır ya da yeniler."
        if has("can") and not has("bekleme süresi"):
            return "Büyü saldırısının yanında can verir; ön safta da duran büyücüler için."
        if has("bekleme süresi"):
            return "Yeteneklerini sık kullanan büyücüler için; bekleme süresini kısaltır."
        if has("hareket hızı"):
            return "Büyü saldırısı ve hareket hızı verir; haritada hızlı dolaşan büyücüler için."
        return "Büyü saldırısını artırır; büyücüler ve büyü hasarı veren kahramanlar için."
    if kat == "Savunma":
        fs, bs = has("fiziksel savunma"), has("büyü savunması")
        if fs and bs:
            return "Hem fiziksel hem büyü hasarına karşı dayanıklılık verir; tank ve dövüşçüler için."
        if fs:
            return "Fiziksel hasar veren rakiplere (nişancı, dövüşçü, suikastçı) karşı dayanıklılık verir."
        if bs:
            return "Büyü hasarı veren rakiplere (büyücüler) karşı dayanıklılık verir."
        if has("fiziksel saldırı"):
            return "Can ve saldırıyı birlikte verir; ön safta savaşan dövüşçüler için."
        return "Can ve dayanıklılık verir; tank ve ön safta duran kahramanlar için."
    return ""


d = json.load(open(sys.argv[1], encoding="utf-8"))
eksik = []
for e in d["esya"]:
    e["ad_tr"] = tr_ad(e["ad"])
    if not e["ad_tr"]:
        eksik.append(e["ad"])
    e["ne"] = ne_ise(e)
if eksik:
    sys.exit("ad yok: " + ", ".join(eksik))
json.dump(d, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("tamam")
