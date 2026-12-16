"""Build trip data (with road routes from OSRM) into trip.json."""
import json, time, urllib.request

P = {  # lat, lng ; approx=True means position not exact
    "airport":      (24.39562, 124.24497, False),
    "orix_yuna":    (24.38820, 124.24432, False),
    "tamatori":     (24.49054, 124.27887, False),
    "hirakubo":     (24.61200, 124.31635, False),
    "kaaraya":      (24.52542, 124.29242, True),
    "yachimun":     (24.39231, 124.24278, False),
    "sana":         (24.33705, 124.18472, False),
    "miyarabashi":  (24.35863, 124.21153, False),
    "hotel":        (24.33970, 124.18593, False),
    "takesan":      (24.34068, 124.15034, False),
    "nicchi":       (24.34254, 124.15590, False),
    "market":       (24.33989, 124.15809, False),
    "otsuka":       (24.34032, 124.15705, False),
    "yaimamura":    (24.40046, 124.14781, False),
    "anparu":       (24.39557, 124.14243, False),
    "kabira":       (24.45280, 124.14384, False),
    "kabirapark":   (24.46133, 124.14303, False),
    "taiwanhi":     (24.40721, 124.17470, False),
    "yonehara":     (24.45399, 124.18856, True),
    "ugan":         (24.45260, 124.07866, False),
    "menya":        (24.33902, 124.15658, False),
    "stelmo":       (24.37206, 124.11565, False),
    "terminal":     (24.33755, 124.15553, False),
    "shops":        (24.33965, 124.15802, False),
    "teppen":       (24.34155, 124.15651, False),
    "orix_yaeyama": (24.33747, 124.17921, False),
    "busstop":      (24.33790, 124.18303, False),
    "yuratiku":     (24.34181, 124.15417, False),
}

Q = {
 "airport":"南ぬ島石垣空港","orix_yuna":"オリックスレンタカー 石垣空港YUNA店","tamatori":"玉取崎展望台",
 "hirakubo":"平久保埼灯台","kaaraya":"かーら家食堂 石垣","yachimun":"やちむん館工房 石垣",
 "miyarabashi":"宮良橋 石垣","hotel":"Hotel Resort Inn Ishigakijima","takesan":"炭火焼肉 たけさん亭 石垣",
 "nicchi":"菓子と珈琲と酒 nicchi 石垣","market":"石垣市公設市場","otsuka":"焼肉 おおつか 本店 石垣",
 "yaimamura":"石垣やいま村","anparu":"名蔵アンパル","kabirapark":"川平公園 石垣","taiwanhi":"台湾農業者入植顕頌碑",
 "yonehara":"米原のヤエヤマヤシ群落","ugan":"御神崎灯台","menya":"石垣島麺処 美崎町店",
 "stelmo":"St.ELMO 石垣","terminal":"石垣港離島ターミナル","shops":"ユーグレナモール",
 "teppen":"てっぺん 石垣市石垣15-4", "yuratiku":"ゆらてぃく市場 石垣", "sana":"サンエー石垣シティ","orix_yaeyama":"オリックスレンタカー 八重山店","busstop":"サンエー前 バス停 石垣",
}

def s(time_, name, note="", place=None, kind="sight", tel=None, walk=False, book=None, stay=None, alt=None, done=False):
    d = {"t": time_, "name": name, "note": note, "kind": kind}
    if done: d["done"] = True
    if alt: d["alt"] = alt
    if book: d["book"] = book
    if stay is not None: d["stay"] = stay
    if place:
        lat, lng, approx = P[place]
        d.update(place=place, lat=lat, lng=lng, q=Q[place])
        if approx:
            d["approx"] = True
    if tel:
        d["tel"] = tel
    if walk:
        d["walk"] = True
    return d


PICKS = {
 "12/16": [
  {"name":"サンエー石垣シティ","tag":"超市","desc":"飯店旁的大型超市，2025 年 6 月重新開幕；有食品館、衣料館、藥妝店、家電，也有 ATM 和餐廳。","hours":"9:00–22:00；真栄里 301-1","q":"サンエー石垣シティ"},
 ],
 "12/17": [
  {"name":"石垣市特產品販売センター","tag":"伴手禮","desc":"公設市場 2 樓，在地調味料、零食、伴手禮集中一處，例如石垣島沙拉醬系列。","hours":"10:00–19:00","q":"石垣市特産品販売センター"},
  {"name":"石垣やいま村","tag":"逛逛","desc":"赤瓦古民家（國家登錄有形文化財）、松鼠猴園、免費民謠表演「家あしび」，也有土產店。","hours":"09:00–17:30；大人 ¥1,200","q":"石垣やいま村"},
 ],
 "12/18": [
  {"name":"やちむん館工房","tag":"選物","desc":"店主挑選的八重山與沖繩本島陶器，加上民具、織物；園區約 9000 坪，有百年榕樹。","hours":"10:00–16:00；週三、六、日休（第 2、4 週六有開）；白保 1960-15","q":"やちむん館工房 石垣"},
  {"name":"Shimaai","tag":"選物","desc":"藍染布品、手帕、小物。","hours":"13:00 或 14:00–19:00（資料不一）；大川 205","q":"shimaai 石垣"},
  {"name":"YouI","tag":"選物","desc":"ミンサー織小物、川平藍色系飾品；在いしがきいちば內。","hours":"9:00–20:00；大川 207-1","q":"YouI 石垣 いしがきいちば"},
  {"name":"Avance","tag":"生活小物","desc":"島產石鹼、茶葉，店內也賣咖啡。","hours":"大川 198-8","q":"Avance 石垣 大川198-8"},
  {"name":"Life style shop 石垣ペンギン","tag":"生活小物","desc":"在地藝術家作品與雜貨，也賣不好買的辺銀食堂石垣島辣油。","hours":"10:00–18:00，週日休；大川 199-1","q":"石垣ペンギン"},
  {"name":"島の装い。STORE","tag":"選物","desc":"やちむん（沖繩陶器）、雜貨、調味料。","hours":"","q":"島の装い。STORE 石垣"},
  {"name":"ゆらてぃく市場","tag":"超市","desc":"JA 八重山的農產市場，石垣島當季蔬果、米、石垣牛，也有點心和調味料可當伴手禮。","hours":"9:00–19:00；新栄町 1-2","q":"ゆらてぃく市場 石垣"},
  {"name":"稲福の泡盛市場","tag":"伴手禮","desc":"約 48 家酒造的泡盛，另有柚子香檬利口酒；就在還車的 ORIX 八重山店旁。","hours":"真栄里 284-1","q":"稲福の泡盛市場"},
 ],
 "12/19": [
  {"name":"石垣の塩 ちんすこう","tag":"伴手禮","desc":"用石垣島海鹽做的金楚糕，比一般的少糖、帶鹹味；個別包裝好分送。","hours":"機場、土產店","q":""},
  {"name":"石垣の塩 島ナッツ","tag":"伴手禮","desc":"鹽味花生點心，南都物產出品。","hours":"機場、土產店","q":""},
  {"name":"ロイズ石垣島 黑糖巧克力","tag":"伴手禮","desc":"用西表島、小濱島黑糖做的巧克力。","hours":"機場","q":""},
  {"name":"石垣島 紅芋クランチ","tag":"伴手禮","desc":"石垣島產紅芋口味的脆片巧克力，12 入。","hours":"機場、土產店","q":""},
 ],
}

days = [
  {"date": "12/16", "dow": "三", "title": "抵達・玉取崎・川平灣", "stops": [
    s("03:10", "出門搭國光 1841", "民權建國路口站牌，松山機場 03:30 首班", kind="move", done=True),
    s("06:35", "IT736 桃園 T1 起飛", kind="move", book={"code":"TYD42Q","tip":"託運 15 kg、手提每人 10 kg"}, done=True),
    s("08:35", "抵達石垣空港", place="airport", kind="move", done=True),
    s("10:00", "ORIX YUNA 店取車", "機場接駁，已登記 IT736", "orix_yuna", "move", "0980-84-4033", book={"code":"247279096","tip":"CDW＋RAP 已含，現場不用再加保險"}, done=True),
    s("", "玉取崎展望台", place="tamatori", done=True),
    s("12:20", "川平灣 玻璃底船・川平公園", "川平マリンサービス", "kabirapark", done=True, stay=150),
    s("", "台灣農業者入植顕頌碑・土地公廟", "名藏水庫旁", "taiwanhi", done=True),
    s("", "入住 Hotel Resort Inn", "大廳平板自助入住；房內有洗衣機", "hotel", "stay", "+81-50-1807-5264", book={"tip":"標準雙床房，3 晚"}, done=True),
    s("17:30", "炭火焼肉 たけさん亭", "", "takesan", "food", book={"code":"X9QQUU","tip":"2 人"}, done=True),
    s("", "回飯店", place="hotel", kind="stay"),
  ]},
  {"date": "12/17", "dow": "四", "title": "市場・やいま村・夕陽", "stops": [
    s("10:00", "飯店出發", "早餐：サンエー 9:00 開門，出發前走過去買", place="hotel", kind="stay"),
    s("", "宮良橋 紅樹林", "12/16 沒去的；橋西側停車場，可走到水邊", "miyarabashi", stay=25, alt="略過，直接去市區"),
    s("", "公設市場・ユーグレナモール", "市場 9:00–19:00；2 樓特產品販売センター 10:00–19:00，不定休；市場無停車場", "market", "shop", stay=75),
    s("12:30", "焼肉 おおつか 本店", "11:00–22:30，不定休；無停車場，車停在市場附近同一處", "otsuka", "food", "0980-87-9611", walk=True),
    s("14:00", "石垣やいま村", "9:00–17:30；古民家、松鼠猴、民謠表演；停車場約 100 台", "yaimamura", stay=75),
    s("", "名藏 Anparu", "名藏濕地，路邊看一下就好", "anparu", stay=20),
    s("", "米原椰子林步道", "約 10 分鐘；周邊工房、黑珍珠店；等日落前的空檔", "yonehara", stay=60, alt="略過，從やいま村直接去御神崎"),
    s("17:30", "御神崎 夕陽", "日落 17:58；停車場約 10 台；冬天風大，外套帶著", "ugan", alt="雲很厚就不去，直接回市區吃飯"),
    s("19:00", "石垣島麺処 美崎町店", "17:00 起營業；附近投幣停車場", "menya", "food", alt="看完夕陽直接回飯店（約 35 分），對面超市買菜回房煮"),
    s("", "回飯店", "サンエー開到 22:00，可順路買隔天早餐", "hotel", "stay"),
  ]},
  {"date": "12/18", "dow": "五", "title": "St.ELMO・購物", "stops": [
    s("10:10", "飯店出發", place="hotel", kind="stay", alt="早餐前一晚在對面超市買，房內吃"),
    s("10:30", "やちむん館工房", "白保 1960-15；10:00–16:00", "yachimun", "shop", "0980-86-8960", stay=60),
    s("12:30", "St.ELMO 午餐", "", "stelmo", "food", book={"code":"Q4VXCY","tip":"2 人"}),
    s("", "離島碼頭・具志堅用高像", place="terminal"),
    s("", "ユーグレナモール選物", "Shimaai（13:00 起）、YouI、Avance、石垣ペンギン、島の装い。STORE", "shops", "shop"),
    s("16:30", "Teppen てっぺん", "", "teppen", "food", book={"tip":"2 人；逾時 30 分未聯絡會取消"}, stay=90),
    s("", "ゆらてぃく市場", "JA 農產市場，買石垣牛、島蔬果回飯店煮宵夜；9:00–19:00", "yuratiku", "shop", stay=25, alt="12/17 已在飯店煮過，可略過直接還車"),
    s("19:00 前", "ORIX 八重山店還車", "", "orix_yaeyama", "move", "0980-83-2727", book={"code":"247279096","tip":"還車前加滿油"}),
    s("", "サンエー石垣シティ", "還車走回飯店順路；買 12/19 早餐、最後補貨", "sana", "shop", walk=True, stay=40),
    s("", "回飯店", "煮石垣牛宵夜；鍋具向櫃台付費借", "hotel", "stay", walk=True),
  ]},
  {"date": "12/19", "dow": "六", "title": "回程", "stops": [
    s("06:30", "飯店出發", "行李帶齊；早餐前一晚買好", "hotel", "stay", stay=0),
    s("06:35", "サンエー前站", "搭 06:45 首班 4 號；錯過就搭計程車", "busstop", "move", walk=True),
    s("07:05", "石垣空港", "有買免稅品：託運前先到海關免稅機刷護照，再報到；商店 07:00 開", "airport", "move"),
    s("09:25", "IT737 起飛", kind="move", book={"code":"TYD42Q","tip":"託運 25 kg、手提每人 10 kg"}),
  ]},
]

CACHE = {}
try:
    for _d in json.load(open("trip.json", encoding="utf-8"))["days"]:
        _prev = None
        for _x in _d["stops"]:
            if "lat" not in _x: continue
            if _prev and "leg" in _x and not _x.get("legApprox"):
                CACHE[(_prev["place"], _x["place"])] = _x["leg"]
            _prev = _x
except Exception:
    pass

def route(a, b, profile="driving"):
    hit = CACHE.get((a["place"], b["place"]))
    if hit:
        return hit["path"], None, hit["km"] * 1000
    rev = CACHE.get((b["place"], a["place"]))
    if rev:
        return rev["path"][::-1], None, rev["km"] * 1000
    url = (f"https://router.project-osrm.org/route/v1/{profile}/"
           f"{a['lng']},{a['lat']};{b['lng']},{b['lat']}?overview=full&geometries=geojson")
    for _ in range(3):
        try:
            r = json.load(urllib.request.urlopen(url, timeout=20))
            rt = r["routes"][0]
            coords = [[round(y, 5), round(x, 5)] for x, y in rt["geometry"]["coordinates"]]
            # thin points to keep file small
            coords = coords[::3] + [coords[-1]] if len(coords) > 60 else coords
            return coords, rt["duration"], rt["distance"]
        except Exception as e:
            time.sleep(2)
    # 路線服務連不到：畫直線，距離用直線 ×1.3 估
    import math
    dy = (b["lat"] - a["lat"]) * 111000
    dx = (b["lng"] - a["lng"]) * 111000 * math.cos(math.radians(a["lat"]))
    return [[a["lat"], a["lng"]], [b["lat"], b["lng"]]], None, math.hypot(dx, dy) * 1.3

for d in days:
    mapped = [x for x in d["stops"] if "lat" in x]
    seen = {}
    for x in mapped:
        x["n"] = seen.setdefault(x["place"], len(seen) + 1)
    for a, b in zip(mapped, mapped[1:]):
        if a["place"] == b["place"]:
            continue
        coords, dur, dist = route(a, b)
        if coords and len(coords) == 2:
            b["legApprox"] = True
        if coords and (a.get("approx") or b.get("approx")):
            coords = [[a["lat"], a["lng"]], [b["lat"], b["lng"]]]
            b["legApprox"] = True
        if coords:
            km = dist / 1000
            town = all(p["lat"] < 24.36 and p["lng"] < 124.20 for p in (a, b))
            b["leg"] = {"path": coords, "min": max(2, round(km / (25 if town else 45) * 60)),
                        "km": round(dist / 1000, 1)}
            if b.get("walk"):
                import math
                dy = (b["lat"] - a["lat"]) * 111000
                dx = (b["lng"] - a["lng"]) * 111000 * math.cos(math.radians(a["lat"]))
                straight = math.hypot(dx, dy) * 1.3
                b["leg"]["km"] = round(straight / 1000, 1)
                b["leg"]["min"] = max(2, round(straight / 75))  # ~4.5 km/h
        time.sleep(1)

for d in days:
    for x in d["stops"]:
        if x["name"] in ("出門搭國光 1841", "IT736 桃園 T1 起飛"): x["tw"] = True
        if d["date"] == "12/19" and x.get("place") == "airport": x["bus"] = True
for d in days:
    d["picks"] = PICKS.get(d["date"], [])
json.dump({"days": days}, open("trip.json", "w", encoding="utf-8"), ensure_ascii=False)
for d in days:
    print(d["date"], [(x["name"], x.get("leg", {}).get("min")) for x in d["stops"]])
