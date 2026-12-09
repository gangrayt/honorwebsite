import json, sys, time, urllib.request, pathlib
OUT = pathlib.Path(sys.argv[1])
R = "https://world.honorofkings.com/zlkdatasys/yuzhouzhan"
def al(u):
    for d in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "honorwebsite/1.0"}), timeout=40) as r:
                return json.loads(r.read())
        except Exception as e:
            if d == 3: print("HATA", u, e, file=sys.stderr); return None
            time.sleep(2 * (d + 1))
liste = al(f"{R}/list/heroList-tr.json")["yzzyxl_5891"]
out = {}
for h in liste:
    no = h["id_6123"]; d = al(f"{R}/hero/detail/tr/{no}.json") or {}
    out[no] = dict(sinif=h["zy_2816"], bolge=h["yxqy_2536"], yer=d.get("zyyx_9786") or h.get("zyyx_9786", ""),
                   soz=d.get("tc_4252", ""), ozet=d.get("js_8921", ""), kimlik=d.get("sf_5061", ""), tur=d.get("zzyx_4309", ""),
                   yetenek_lore=d.get("nl_7967", ""),
                   kostum=[k.get("pfjsbt_8473", "") for k in (d.get("pfjslb_6522") or []) if isinstance(k, dict) and k.get("pfjsbt_8473")])
    time.sleep(0.15)
json.dump(out, open(OUT, "w"), ensure_ascii=False, indent=1)
print(len(out))
