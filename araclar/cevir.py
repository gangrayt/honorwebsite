#!/usr/bin/env python3
"""veri.json içindeki eşya açıklamalarını Türkçeye çevirir; İngilizce asıl metin 'en' alanında kalır."""
import json, re, sys

YOL = sys.argv[1]

# Özellik satırları: "+60 Physical Attack" -> "+60 Fiziksel Saldırı"
OZ = [
    ("Physical Attack", "Fiziksel Saldırı"),
    ("Magical Attack", "Büyü Saldırısı"),
    ("Attack Speed", "Saldırı Hızı"),
    ("Critical Rate", "Kritik Vuruş Şansı"),
    ("Cooldown Reduction", "Bekleme Süresi Azaltma"),
    ("Max Health", "Maksimum Can"),
    ("Max Mana", "Maksimum Mana"),
    ("Physical Defense", "Fiziksel Savunma"),
    ("Magical Defense", "Büyü Savunması"),
    ("Magic Defense", "Büyü Savunması"),
    ("Physical Lifesteal", "Fiziksel Can Çalma"),
    ("Magical Lifesteal", "Büyü Can Çalma"),
    ("Movement Speed", "Hareket Hızı"),
]


def ozellik(s):
    m = re.fullmatch(r"([+\-]?\s*[\d.,]+%?)\s+Health/(\d+)s", s)
    if m:
        return f"{m[1]} Can yenilenmesi ({m[2]} saniyede)"
    m = re.fullmatch(r"([+\-]?\s*[\d.,]+%?)\s+Mana/(\d+)s", s)
    if m:
        return f"{m[1]} Mana yenilenmesi ({m[2]} saniyede)"
    for en, tr in OZ:
        m = re.fullmatch(r"([+\-]?\s*[\d.,]+%?)\s+" + en + r"\.?", s)
        if m:
            return f"{m[1]} {tr}"
    m = re.fullmatch(r"([+\-]?\s*[\d.,]+%?)\s+Health", s)
    if m:
        return f"{m[1]} Can"
    m = re.fullmatch(r"([+\-]?\s*[\d.,]+%?)\s+Max Health([\d.,]+)", s)  # "+1000 Max Health1" gibi wiki yazım hatası
    if m:
        return f"{m[1]} Maksimum Can"
    return None


RALLY = ("Aktif - Toplanma: Menzildeki dost kahramanların Hareket Hızı 3 saniye boyunca kademeli artar; "
         "5 saniyeliğine en çok %50–%260 Hareket Hızı artışına ulaşır. Etkilenen kahramanlar bu artışı, hızlanma "
         "etkisi olmayan yakındaki dostlarıyla paylaşır. Düşman kahramana saldırınca ya da ondan saldırı alınca etki biter.")
MIRROR = ("Aktif - Ayna Alanı: 1200 menzildeki düşman kahramanlara 2 saniye içinde 4 kez hasar verir; her biri "
          "hedefin mevcut Canının %6'sı kadar büyü hasarıdır ve %50 yavaşlatır. Çalılıktaki kahramanları açığa çıkarır.")
MIRROR_CD = "(Bekleme süresi: 60 sn. Hiçbir hedef vurulmazsa bekleme süresinin %70'i geri verilir.)"
STARBURST = ("Aktif - Yıldız Patlaması: Kullananı menzildeki bir dost kahramana bağlar (varsayılan olarak Canı en düşük "
             "olana). İki kahraman da 5 saniye içinde (500–1.060 + Canın %20'si) Can ve %25 Mana yeniler. Birbirlerinden "
             "fazla uzaklaşırlarsa bağ kopar. Düşman kahramana saldırmak ya da ondan saldırı almak bu yenilenmeyi %20'ye "
             "düşürür. Her 50 saniyede 1 yük biriktirir, en çok 2 yük. (Bekleme süresi: 5 sn)")

TR = {
    "Passive - Revive: Recovers 400-610 Health over 5s when Health drops below 30%. (Cooldown: 20s)":
        "Pasif - Diriliş: Can %30'un altına düşünce 5 saniye içinde 400–610 Can yeniler. (Bekleme süresi: 20 sn)",
    "Passive - Recuperation: Grants 20% Physical Skill Lifesteal":
        "Pasif - İyileşme: %20 fiziksel yetenek can çalma verir.",
    "Passive - Sunder: Physical Pierce +10% (doubled for ranged heroes)":
        "Pasif - Yarma: +%10 Fiziksel Delme (menzilli kahramanlarda iki katı).",
    "Passive - Dark Curtain: When taking fatal damage instead of dying immediatly, gains invincible effect and 30% Movement Speed for 1s (0.5s for ranged heroes). (Cooldown: 120s)":
        "Pasif - Kara Perde: Öldürücü hasar alınca hemen ölmek yerine 1 saniyeliğine (menzilli kahramanlarda 0,5 saniye) yenilmezlik ve %30 Hareket Hızı kazanır. (Bekleme süresi: 120 sn)",
    "Passive - Destruction: Basic attacks deal additional physical damage equal to 6%–8% of the target's current Health.":
        "Pasif - Yıkım: Temel saldırılar, hedefin mevcut Canının %6–%8'i kadar ek fiziksel hasar verir.",
    "Active -Skypiercer: Enhances the next Basic Attack, knocks back target and deals an extra (50%, physical damage (Knockback only effective for ranged heroes.)(Cooldown: 30s)":
        "Aktif - Gökdelen: Sonraki temel saldırıyı güçlendirir; hedefi geri iter ve ek (%50) fiziksel hasar verir. Geri itme yalnız menzilli kahramanlarda işler. (Bekleme süresi: 30 sn)",
    "Passive - Sever: Physical Pierce +60":
        "Pasif - Kesik: +60 Fiziksel Delme.",
    "Passive - Revive: Recovers 375-750 Health":
        "Pasif - Diriliş: 375–750 Can yeniler.",
    "Passive - Imperil: Dealing damage with basic attacks or skills reduces the target's health recovery and lifesteal by 35% for 2.5 seconds.":
        "Pasif - Tehlike: Temel saldırı ya da yetenekle hasar vermek, hedefin can yenilenmesini ve can çalmasını 2,5 saniyeliğine %35 azaltır.",
    "Active-Dispel: Grants 30% damage reduction for 3s. Can be used while crowd controlled.":
        "Aktif - Arınma: 3 saniyeliğine %30 hasar azaltma verir. Kitle kontrolü altındayken de kullanılabilir.",
    "Passive-Maim: Grants 10-20% slow to opposing target for 3s.":
        "Pasif - Sakatlama: Karşıdaki hedefi 3 saniyeliğine %10–%20 yavaşlatır.",
    "Cooldown: 75s. (Season 13 Patch)":
        "Bekleme süresi: 75 sn. (13. sezon yaması)",
    "Active - Dispel: Removes all crowd control effects. Increases damage reduction by 40% and Movement Speed by 30% with terrain ignored for 3s. Killing an enemy hero refreshes the effectduration.":
        "Aktif - Arınma: Bütün kitle kontrolü etkilerini kaldırır. 3 saniyeliğine hasar azaltmayı %40, Hareket Hızını %30 artırır ve araziden geçmeyi sağlar. Bir düşman kahraman öldürmek etkinin süresini yeniler.",
    "Passive Cooldown: 75s (Season 13 Patch)":
        "Pasif bekleme süresi: 75 sn (13. sezon yaması)",
    "Passive - Sunder: 30% Physical Pierce":
        "Pasif - Yarma: %30 Fiziksel Delme.",
    "Passive-Daybreak: Increases Basic Attack range by 125 (applied to ranged heroes only) and Movement Speed by 20% for 5s.":
        "Pasif - Şafak: 5 saniyeliğine temel saldırı menzilini 125 (yalnız menzilli kahramanlarda), Hareket Hızını %20 artırır.",
    "Passive-Precise: Increase Basic Attack damage by 25 for 5s":
        "Pasif - İsabet: 5 saniyeliğine temel saldırı hasarını 25 artırır.",
    "Passives Cooldowns: 75s (Season 13 Patch)":
        "Pasiflerin bekleme süresi: 75 sn (13. sezon yaması)",
    "Passive - Maim: When a skill lands a hit, slow the first enemy hero hit by 10% for 3s. (Cooldown: 8s)":
        "Pasif - Sakatlama: Bir yetenek isabet edince vurulan ilk düşman kahramanı 3 saniyeliğine %10 yavaşlatır. (Bekleme süresi: 8 sn)",
    "Active - Daybreak: Increases Basic Attack range by 150 and Movement Speed by 40% and grants Basic Attacks 30% extra damage to enemy nearby the target for 5s The range and damage bonuses are applied to ranged heroes only.":
        "Aktif - Şafak: 5 saniyeliğine temel saldırı menzilini 150, Hareket Hızını %40 artırır; temel saldırılar hedefin yakınındaki düşmanlara %30 ek hasar verir. Menzil ve hasar artışı yalnız menzilli kahramanlarda geçerlidir.",
    "Passive Cooldown : 75s (Season 13 Patch)":
        "Pasif bekleme süresi: 75 sn (13. sezon yaması)",
    "Passive - Precision: Basic Attack Damage +40":
        "Pasif - İsabet: Temel saldırı hasarı +40.",
    "Passive - Torment: When a skills hits a target, deals magical damage equal to 3% Health of their current Health 4 times over 3s (up to 200 damage to monster). (Cooldown: 3s)":
        "Pasif - İşkence: Bir yetenek hedefe isabet edince 3 saniye içinde 4 kez, hedefin mevcut Canının %3'ü kadar büyü hasarı verir (canavarlara en çok 200). (Bekleme süresi: 3 sn)",
    "Active -Moonguard: Grants immunity to all effects but renders the user unable to move, attack, or use skills for 1.5s. When the effect wears off, grants a 60% Movement Speed bonus that diminishes over 2s and restores a total of (1000 +100%) Health. (Cooldown:75s)":
        "Aktif - Ay Kalkanı: 1,5 saniyeliğine bütün etkilere karşı bağışıklık verir, ama kullanan bu sürede hareket edemez, saldıramaz, yetenek kullanamaz. Etki bitince 2 saniyede azalan %60 Hareket Hızı verir ve toplam (1000 + %100) Can yeniler. (Bekleme süresi: 75 sn)",
    "Active-Moonguard: Grants immunity to all effects but renders the user unable to move, attack, or use skills for 1.5s":
        "Aktif - Ay Kalkanı: 1,5 saniyeliğine bütün etkilere karşı bağışıklık verir, ama kullanan bu sürede hareket edemez, saldıramaz, yetenek kullanamaz.",
    "Active Cooldown: 75s (Season 13 Patch)":
        "Aktif bekleme süresi: 75 sn (13. sezon yaması)",
    "Passive -Conflagration: Burns enemies within range of 378 every second, dealing (1.5% max health)magical damage. Deals double damage to minions and monster":
        "Pasif - Yangın: 378 menzildeki düşmanları her saniye yakar, (maksimum Canın %1,5'i kadar) büyü hasarı verir. Minyonlara ve canavarlara iki kat hasar verir.",
    "Passive -Imperil: When an enemy is inflicted with a burning effect, it reduces their Health recovery and Lifesteal by 35% lasting 2.5 seconds":
        "Pasif - Tehlike: Yanma etkisi alan düşmanın can yenilenmesini ve can çalmasını 2,5 saniyeliğine %35 azaltır.",
    "Active - Blood Fury: Gradually depletes 30% of the current Health, gains a shield equal to (40% Health)":
        "Aktif - Kan Öfkesi: Mevcut Canın %30'unu kademeli olarak harcar, (Canın %40'ı kadar) kalkan kazanır.",
    "Passive - Apoplexy: Basic Attack deals physical damage equal to 1.5% of max health and damage is increased by 25%-50% when Health is below 50%.":
        "Pasif - Kan Hücumu: Temel saldırı maksimum Canın %1,5'i kadar fiziksel hasar verir; Can %50'nin altındayken bu hasar %25–%50 artar.",
    "Active - lmpact: Create a frost field within a range of 450, slowing enemies by 30-60% After 0.75s, freezes enemies within a range of 450 for 0.75s. dealing 100-200 magical damage to them.":
        "Aktif - Darbe: 450 menzilde bir buz alanı açar, düşmanları %30–%60 yavaşlatır. 0,75 saniye sonra 450 menzildeki düşmanları 0,75 saniyeliğine dondurur ve 100–200 büyü hasarı verir.",
    "Passive - Ice Armor: After being hard crowd controlled (excluding suppression), grants a shield equal to 10% Health and 10% Resistance.":
        "Pasif - Buz Zırhı: Sert kitle kontrolü aldıktan sonra (bastırma hariç) Canın %10'u kadar kalkan ve %10 Direnç verir.",
    "Passive - Frost Shock: Fires an ice blast at the enemy when losing 10% or more of current Health from a single attack, dealing 130-260 magical damage to enemies within range and reducing their Attack Speed by 15% and Movement Speed by 30% for 2s. (Cooldown: 2s).":
        "Pasif - Buz Şoku: Tek bir saldırıda mevcut Canın %10'u ya da fazlası kaybedilince düşmana buz patlaması atar; menzildeki düşmanlara 130–260 büyü hasarı verir, 2 saniyeliğine Saldırı Hızlarını %15, Hareket Hızlarını %30 azaltır. (Bekleme süresi: 2 sn)",
    "Active - Blood Fury: Gradually depletes 30% of the current Health, gains a shield equal to (50% Health), and increases Physical Attack by 80 over 4s. During this period, deals (8% Health) extra magical damage per second to nearby enemies (up to 200 damage to monsters).":
        "Aktif - Kan Öfkesi: Mevcut Canın %30'unu kademeli olarak harcar, (Canın %50'si kadar) kalkan kazanır ve 4 saniye boyunca Fiziksel Saldırıyı 80 artırır. Bu sürede yakındaki düşmanlara saniyede (Canın %8'i kadar) ek büyü hasarı verir (canavarlara en çok 200).",
    "Passive - Countersiege: Enters Countersiege stage for 3s reflecting 35% of damage taken back at the enemy as true damage (damage diminishes with distance, up to 50%)":
        "Pasif - Karşı Kuşatma: 3 saniyeliğine karşı kuşatma durumuna girer, alınan hasarın %35'ini düşmana gerçek hasar olarak geri yansıtır (hasar uzaklıkla en çok %50 azalır).",
    "Active - Impact: Freezes enemies with in a range of 600 for 0.5s. deals 60-200 magical damage to them, and slows them by 90% for 1s. If the target's Movement Speed or Attack Speed was already reduced, it is frozen for an extra 0.5s.":
        "Aktif - Darbe: 600 menzildeki düşmanları 0,5 saniyeliğine dondurur, 60–200 büyü hasarı verir ve 1 saniyeliğine %90 yavaşlatır. Hedefin Hareket Hızı ya da Saldırı Hızı zaten azalmışsa 0,5 saniye daha donar.",
    "Active - Rescue: Allied heroes within range gain a shield that negates 680-1,800 damage for 3s.(Cooldown:60s)":
        "Aktif - Kurtarma: Menzildeki dost kahramanlar 3 saniyeliğine 680–1.800 hasarı emen bir kalkan kazanır. (Bekleme süresi: 60 sn)",
    "(Cooldown : 60s. If there are no targets hit, 70% of the Cooldown will be restored.)": MIRROR_CD,
}


def pasif(s):
    if s in TR:
        return TR[s]
    if s.startswith("Active - Rally"):
        return RALLY + " (Bekleme süresi: 100 sn)"
    if s.startswith("Active - Mirror Domain"):
        return MIRROR + (" " + MIRROR_CD if "Cooldown" in s else "")
    if s.startswith("Active - Starburst"):
        return STARBURST
    return None


d = json.load(open(YOL, encoding="utf-8"))
eksik = []
for e in d["esya"]:
    oz_en, pas_en = [], list(e.get("pasif_en") or e["pasif"])
    for x in (e.get("ozellik_en") or e["ozellik"]):
        m = re.match(r"^([+\-]?\s*[\d.,]+%?\s+Movement Speed)\s+(Active - .*)$", x)
        if m:  # wiki'de iki satır birleşmiş
            oz_en.append(m[1]); pas_en.insert(0, m[2])
        elif re.match(r"^\(?\s*Cooldown|^Passive|^Active", x):
            pas_en.append(x)
        else:
            oz_en.append(x)
    e["ozellik_en"], e["pasif_en"] = oz_en, pas_en
    e["ozellik"] = [ozellik(x) for x in oz_en]
    e["pasif"] = [pasif(x) for x in pas_en]
    for en, tr in list(zip(oz_en, e["ozellik"])) + list(zip(pas_en, e["pasif"])):
        if tr is None:
            eksik.append(f"{e['ad']}: {en}")
if eksik:
    print("ÇEVRİLMEDİ:\n" + "\n".join(eksik))
    sys.exit(1)
json.dump(d, open(YOL, "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print("tamam", len(d["esya"]))
