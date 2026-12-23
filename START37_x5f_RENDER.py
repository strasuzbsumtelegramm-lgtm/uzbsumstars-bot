
# BOT DLYA PYDROID - TOLKO STANDARTNAYA BIBLIOTEKA PYTHON
# V Pydroid NICHEGO USTANAVLIVAT NE NADO - ni pip, ni dop. biblioteki
# Prosto: otkroy etot file v Pydroid -> vstav token -> nazhmi Run
import os, threading
from http.server import BaseHTTPRequestHandler, HTTPServer
def _dummy_handler():
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200); self.end_headers(); self.wfile.write(b'OK')
        def log_message(self, *a): pass
    return H
def _start_dummy():
    try:
        port=int(os.getenv('PORT', '10000'))
        HTTPServer(('0.0.0.0', port), _dummy_handler()).serve_forever()
    except: pass
threading.Thread(target=_start_dummy, daemon=True).start()
# RENDER_PORT_SERVER
BOT_TOKEN = os.getenv("BOT_TOKEN", "") or "VSTAV_SVOY_TOKEN_SYUDA"
ADMIN_ID = 8287630113
OWNER_ID = 8287630113
ADMIN_USERNAME = "starssums2"
CARD_NUMBER = "5614682972140331"
ADMIN_NAME = "Akbar Usmanov"
import os, json, time, urllib.request, urllib.parse, threading
PROMO_CODE = "NG27AA"
PRICES = {50: 12350, 100: 25000, 200: 45000, 500: 110000, 1000: 215000}
PREMIUM = {3: 160000, 6: 215000, 12: 385000}
NFTS_ORIGINAL = {"chill_flames": ("Chill Flames", 73500), "vice_creams": ("Vice Creams", 73500), "easter_eggs": ("Easter Eggs", 73500), "ice_creams": ("Ice Creams", 73500), "lol_pops": ("Lol Pops", 73500), "instant_ramen": ("Instant Ramen", 73500), "pool_floats": ("Pool Floats", 73500), "xmas_stockings": ("Xmas Stockings", 73500), "candy_canes": ("Candy Canes", 73500), "tama_gadgets": ("Tama Gadgets", 73500), "lunar_snakes": ("Lunar Snakes", 73500), "big_years": ("Big Years", 73500), "winter_wreaths": ("Winter Wreaths", 59250), "victory_medals": ("Victory Medals", 76440), "jester_hats": ("Jester Hats", 76050), "happy_brownies": ("Happy Brownies", 78750), "mirage_lamps": ("Mirage Lamps", 78750), "pet_snakes": ("Pet Snakes", 78750), "spiced_wines": ("Spiced Wines", 78750), "pretty_posies": ("Pretty Posies", 78100), "ginger_cookies": ("Ginger Cookies", 82500), "stellar_rockets": ("Stellar Rockets", 83000), "party_sparklers": ("Party Sparklers", 84000), "cookie_hearts": ("Cookie Hearts", 84000), "money_pots": ("Money Pots", 84000), "restless_jars": ("Restless Jars", 85160), "mousse_cakes": ("Mousse Cakes", 89250), "desk_calendars": ("Desk Calendars", 87000), "witch_hats": ("Witch Hats", 100000), "bow_ties": ("Bow Ties", 100000), "sky_stilettos": ("Sky Stilettos", 105000), "cupid_charms": ("Cupid Charms", 110000)}
API = "https://api.telegram.org/bot" + BOT_TOKEN + "/"
def load_json(n, d):
    try:
        with open(n, encoding="utf-8") as f: return json.load(f)
    except: return d
def save_json(n, d):
    with open(n, "w", encoding="utf-8") as f: json.dump(d, f, ensure_ascii=False, indent=2)
def api(method, data=None, photo=None):
    url = API + method
    if photo:
        # photo via file_id - prosto JSON
        data = data or {}; data["photo"] = photo
    payload = json.dumps(data or {}).encode()
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=35) as r: return json.loads(r.read().decode())
    except Exception as e:
        print("API error", method, e); return {"ok": False}
def send(cid, txt, kb=None, photo=None):
    if photo:
        d = {"chat_id": cid, "caption": txt[:1000]}
        if kb: d["reply_markup"] = kb
        return api("sendPhoto", d, photo=photo)
    d = {"chat_id": cid, "text": txt}
    if kb: d["reply_markup"] = kb
    return api("sendMessage", d)
def edit(cid, mid, txt, kb=None):
    d = {"chat_id": cid, "message_id": mid, "text": txt}
    if kb is not None: d["reply_markup"] = kb
    return api("editMessageText", d)
def answer_cb(cb, txt, alert=False):
    return api("answerCallbackQuery", {"callback_query_id": cb, "text": txt[:200], "show_alert": alert})
def btn(t, d): return {"text": t, "callback_data": d}
def kb(rows): return {"inline_keyboard": rows}
def get_lang(uid):
    return load_json("langs.json", {}).get(str(uid), "ru")  # по умолчанию - русский
def set_lang(uid, l):
    x = load_json("langs.json", {}); x[str(uid)] = l; save_json("langs.json", x)
def get_state(uid):
    return load_json("states.json", {}).get(str(uid), {"state": "", "data": {}})
def save_state(uid, st):
    s = load_json("states.json", {}); s[str(uid)] = st; save_json("states.json", s)
def clear_state(uid):
    s = load_json("states.json", {})
    if str(uid) in s: del s[str(uid)]; save_json("states.json", s)
def save_user_map(uid, username, name):
    mp = load_json("user_map.json", {})
    if username: mp[str(username).lower().lstrip("@")] = {"id": uid, "name": name, "username": username}
    mp[str(uid)] = {"id": uid, "name": name, "username": username}
    save_json("user_map.json", mp)
def find_user_by_input(inp):
    mp = load_json("user_map.json", {}); key = inp.strip().lstrip("@").lower()
    if key in mp: return mp[key]
    if inp.strip() in mp: return mp[inp.strip()]
    return None
def all_users_list():
    # Все, кто КОГДА-ТО заходил в бот, писал или нажимал кнопки
    mp = load_json("user_map.json", {}); seen = {}
    for x in mp.values():
        if x.get("id"): seen[str(x["id"])] = x
    # + кто делал заказы (даже если user_map стёрся)
    for x in load_json("orders.json", []):
        uid = str(x.get("user_id") or "")
        if uid and uid not in seen: seen[uid] = {"id": int(uid), "name": x.get("name",""), "username": (x.get("username") or "").lstrip("@")}
    # + кто использовал промокод / рефералку
    for x in load_json("referrals.json", {}).keys():
        if x not in seen: seen[x] = {"id": int(x), "name": "", "username": ""}
    # + кто получал предупреждения / мут / бан
    for uid in load_json("violations.json", {}).keys():
        if uid not in seen: seen[uid] = {"id": int(uid), "name": "", "username": ""}
    # + кто оставлял отзывы
    for x in load_json("pending_reviews.json", []) + load_json("reviews.json", []):
        uid = str(x.get("user_id") or "")
        if uid and uid not in seen: seen[uid] = {"id": int(uid), "name": x.get("name",""), "username": (x.get("username") or "").lstrip("@")}
    return list(seen.values())
def users_pick_kb(prefix):
    # Кто покупал - из заказов, даже если удалил сообщения и без username
    bought = {str(x.get("user_id")) for x in load_json("orders.json", []) if x.get("user_id")}
    rows = []
    for x in reversed(all_users_list()[-50:]):
        name = (x.get("name") or "Без имени")[:20]; un = x.get("username")
        tag = "🛒 покупал" if str(x["id"]) in bought else "💬 писал/заходил"
        label = f"{name} ({'@'+un if un else 'без username'}) - {tag}"
        rows.append([btn(label[:40], f"{prefix}_{x['id']}")])
    rows.append([btn("✍️ Ввести ID / @username вручную", f"{prefix}_manual")])
    rows.append([btn("⬅️ Назад", "back")])
    return kb(rows)

OFF_DURATIONS=[(3600,"1 час"),(10800,"3 часа"),(21600,"6 часов"),(43200,"12 часов"),(86400,"1 день"),(259200,"3 дня"),(604800,"7 дней"),(0,"навсегда, пока сам не включу")]
def fmt_dt(ts):
    return time.strftime("%d.%m.%Y в %H:%M", time.gmtime(ts+5*3600))
def off_info():
    return load_json("shop_off.json", {})
def is_shop_off():
    d=off_info()
    if not d.get("off"): return False
    until=d.get("until",0)
    if until and time.time()>=until:
        save_json("shop_off.json", {"off": False}); return False
    return True
def set_shop_off(v, seconds=0, label=""):
    if v:
        until=(time.time()+seconds) if seconds else 0
        save_json("shop_off.json", {"off": True, "until": until, "label": label, "since": time.time()})
    else:
        save_json("shop_off.json", {"off": False})
def off_text_user():
    d=off_info(); until=d.get("until",0); label=d.get("label","")
    if until:
        left=max(0,int(until-time.time())); h=left//3600; m=(left%3600)//60
        left_txt=(f"{h} ч {m} мин" if h else f"{m} мин")
        return ("🛠 Простите, технические работы.\n"
                "Извините за неудобства.\n\n"
                f"Бот включится через: {label}\n"
                f"Дата включения: {fmt_dt(until)} (Ташкент)\n"
                f"Осталось ждать: {left_txt}\n\n"
                "🇺🇿 Kechirasiz, texnik ishlar.\n"
                f"Bot {fmt_dt(until)} da yoqiladi.")
    return ("🛠 Простите, технические работы.\n"
            "Извините за неудобства.\n\n"
            "Бот включится позже, админ сам его включит.\n\n"
            "🇺🇿 Kechirasiz, texnik ishlar. Bot keyinroq yoqiladi.")
def off_choose_kb():
    rows=[]; row=[]
    for sec,label in OFF_DURATIONS:
        row.append(btn("⏰ "+label, f"owner_off_{sec}"))
        if len(row)==2: rows.append(row); row=[]
    if row: rows.append(row)
    rows.append([btn("⬅️ Назад", "owner_panel")])
    return kb(rows)
def off_owner_text():
    d=off_info(); until=d.get("until",0)
    if until:
        return f"🛑 Бот ВЫКЛЮЧЕН\n\nНа сколько: {d.get('label','')}\nВключится сам: {fmt_dt(until)} (Ташкент)\n\nЛюдям бот пишет:\n\n"+off_text_user()
    return "🛑 Бот ВЫКЛЮЧЕН\n\nНа сколько: навсегда\nВключится только когда ты нажмёшь /on\n\nЛюдям бот пишет:\n\n"+off_text_user()
def get_promos():
    return load_json("promos.json", {})
def save_promos(x):
    save_json("promos.json", x)
def ensure_default_promos():
    pp=get_promos()
    for code,val in {"NG27AA":{"active":True,"count":4,"used":[],"prize":"50 stars"},"NFT2027":{"active":True,"count":1,"used":[],"prize":"random NFT"},"NG20271000":{"active":True,"count":2,"used":[],"prize":"100 stars"}}.items():
        if code not in pp: pp[code]=val
    save_promos(pp); return pp
def admin_has(username, right):
    a=get_admins().get((username or '').lstrip('@').lower()); return bool(a and a.get(right))
def is_owner(uid):
    return uid==OWNER_ID
def get_admins():
    d=load_json("admins.json", {})
    if "starssums2" not in d:
        d["starssums2"]={"mute":True,"unmute":True,"unban":True}; save_json("admins.json", d)
    return d
def save_admins(d):
    save_json("admins.json", d)
def check_referral_tier1(rid):
    try:
        refs=load_json("referrals.json", {}); orders=load_json("orders.json", [])
        inv=refs.get(str(rid), [])
        if isinstance(inv, dict): inv=inv.get("invited", [])
        ids=[str(x) for x in inv]; buyers=set()
        for o in orders:
            if str(o.get("user_id")) in ids and "50" in str(o.get("item","")): buyers.add(str(o.get("user_id")))
        if len(buyers)<5: return False
        rw=load_json("referral_rewarded_tier1.json", {})
        if str(rid) in rw: return False
        rw[str(rid)]={"buyers":len(buyers)}; save_json("referral_rewarded_tier1.json", rw); return True
    except: return False
def check_referral_reward(rid):
    try:
        refs=load_json("referrals.json", {}); orders=load_json("orders.json", [])
        inv=refs.get(str(rid), [])
        if isinstance(inv, dict): inv=inv.get("invited", [])
        ids=[str(x) for x in inv]
        if len(ids)<50: return False
        buyers=set()
        for o in orders:
            if str(o.get("user_id")) in ids and "25" in str(o.get("item","")): buyers.add(str(o.get("user_id")))
        if len(buyers)<25: return False
        rw=load_json("referral_rewarded.json", {})
        if str(rid) in rw: return False
        rw[str(rid)]={"buyers":len(buyers)}; save_json("referral_rewarded.json", rw); return True
    except: return False

def main_kb(uid):
    lang = get_lang(uid)
    if lang == "uz":
        items = [("⭐ Stars", "buy"), ("💎 NFT", "buy_nft"), ("👑 Premium", "buy_premium"), ("💰 Balans", "balance"), ("🎁 Промокод", "promo"), ("👥 Referal", "ref"), ("📋 Tarix", "history"), ("⭐ Fikrlar", "reviews"), ("💬 Yordam", "support"), ("🌐 Til", "lang_change")]
    else:
        items = [("⭐ Звёзды", "buy"), ("💎 NFT", "buy_nft"), ("👑 Premium", "buy_premium"), ("💰 Баланс", "balance"), ("🎁 Промокод", "promo"), ("👥 Рефералка", "ref"), ("📋 История", "history"), ("⭐ Отзывы", "reviews"), ("💬 Поддержка", "support"), ("🌐 Язык", "lang_change")]
    rows = [[btn(a, b), btn(c, d)] for (a, b), (c, d) in zip(items[0::2], items[1::2])]
    rows.append([{"text": "🎄 Last Christmas (оригинал)", "url": "https://youtu.be/KhqNTjbQ71A"}])
    if uid == OWNER_ID:
        rows.append([btn("👑 Владелец", "owner_panel")])
        rows.append([btn("Admin", "admin")])
    else:
        try:
            _uids=load_json("admin_uids.json", {})
            if str(uid) in [str(v) for v in _uids.values()]:
                rows.append([btn("Admin", "admin")])
        except: pass
    return kb(rows)
def main_reply_kb(uid):
    if uid == ADMIN_ID: return main_kb(uid)
    lang = get_lang(uid)
    if lang == "uz": texts = ["⭐ Stars", "💎 NFT", "👑 Premium", "💰 Balans", "🎁 Промокод", "👥 Referal", "📋 Tarix", "⭐ Fikrlar", "💬 Yordam", "🌐 Til"]
    else: texts = ["⭐ Звёзды", "💎 NFT", "👑 Premium", "💰 Баланс", "🎁 Промокод", "👥 Рефералка", "📋 История", "⭐ Отзывы", "💬 Поддержка", "🌐 Язык"]
    rows = [[{"text": a}, {"text": b}] for a, b in zip(texts[0::2], texts[1::2])]
    return {"keyboard": rows, "resize_keyboard": True}
REPLY_TEXTS = {"⭐ Звёзды": "buy", "💎 NFT": "buy_nft", "👑 Premium": "buy_premium", "💰 Баланс": "balance", "🎁 Промокод": "promo", "👥 Рефералка": "ref", "📋 История": "history", "⭐ Отзывы": "reviews", "💬 Поддержка": "support", "🌐 Язык": "lang_change", "⭐ Stars": "buy", "💰 Balans": "balance", "📋 Tarix": "history", "⭐ Fikrlar": "reviews", "💬 Yordam": "support", "🌐 Til": "lang_change", "👥 Referal": "ref", "⭐ Купить звёзды": "buy", "💎 Купить NFT": "buy_nft", "👑 Telegram Premium": "buy_premium", "📋 История заказов": "history", "⭐ Отзывы клиентов": "reviews", "💬 Поддержка": "support", "🌐 Язык / Til": "lang_change", "⭐ Stars sotib olish": "buy", "💎 NFT sotib olish": "buy_nft", "📋 Buyurtmalar tarixi": "history", "⭐ Mijozlar fikrlari": "reviews", "💬 Yordam": "support", "🌐 Til / Язык": "lang_change"}
def send_main(uid, cid, txt):
    if uid == ADMIN_ID: return send(cid, txt, main_kb(uid))
    return send(cid, txt, main_reply_kb(uid))
def cancel_kb(uid): return kb([[btn("❌ Отменить заказ", "cancel")]])
def back_kb(uid): return kb([[btn("⬅️ Назад", "back")]])
def to_admin(txt, photo=None):
    return send(ADMIN_ID, txt, main_kb(ADMIN_ID), photo=photo)
def check_mute_ban(uid):
    v = load_json("violations.json", {}); info = v.get(str(uid), {}); now = time.time()
    if info.get("banned_until", 0) > now:
        left = int((info["banned_until"] - now) // 3600); return f"Ty zablokirovan v bote na 5 dney.\nPrichina: mnogo raz prisylal ne chek.\nOstalos: {left//24} dn. {left%24} ch."
    if info.get("muted_until", 0) > now:
        left = int((info["muted_until"] - now) // 60)
        return f"Ty v mute.\nPrichina: prisylal ne chek.\nOstalos: {left//60} ch. {left%60} min." if left >= 60 else f"Ty v mute. Ostalos: {left} min."
    return None
def add_violation(uid, cid):
    v = load_json("violations.json", {}); info = v.get(str(uid), {"count": 0, "muted_until": 0, "banned_until": 0}); info["count"] += 1; cnt = info["count"]; now = time.time()
    if cnt >= 15:
        info["banned_until"] = now + 5*24*3600; v[str(uid)] = info; save_json("violations.json", v)
        send(cid, f"BAN NA 5 DNEY\n\nEto uzhe {cnt}-e preduprezhdenie!\nTy mnogo raz prisylal ne chek.\nTy zablokirovan na 5 dney.", main_kb(uid)); to_admin(f"BAN 5 DNEY\nKlient ID: {uid}\nPrichina: {cnt} raz prisylal ne chek."); return True
    if cnt >= 10:
        info["muted_until"] = now + 24*3600; v[str(uid)] = info; save_json("violations.json", v)
        send(cid, f"MUT NA 1 DEN\n\nEto uzhe {cnt}-e preduprezhdenie!\nTy v mute na 1 den.", main_kb(uid)); to_admin(f"MUT 1 DEN\nKlient ID: {uid}\nPrichina: {cnt} raz prisylal ne chek."); return True
    if cnt in (3, 6, 9):
        info["muted_until"] = now + 3600; v[str(uid)] = info; save_json("violations.json", v)
        send(cid, f"MUT NA 1 CHAS\n\nEto uzhe {cnt}-e preduprezhdenie!\nTy v mute na 1 chas.", main_kb(uid)); to_admin(f"MUT 1 CHAS\nKlient ID: {uid}\nPrichina: {cnt} raz prisylal ne chek."); return True
    v[str(uid)] = info; save_json("violations.json", v)
    send(cid, f"PREDUPREZHDENIE {cnt}/3\n\nTy nazhal Kupit, a prisylal ne foto cheka.\n\nPrishli imenno FOTO cheka, a ne tekst, stiker ili chto-to drugoe.\n\nEsli budet 3 - mut na 1 chas.\n10 - mut na 1 den.\n15 - ban na 5 dney.", cancel_kb(uid)); return False
def used_unique():
    s = load_json("states.json", {})
    return {x.get("data", {}).get("unique_amount") for x in s.values() if x.get("data", {}).get("unique_amount")}
def free_unique(a): pass
def check_expired():
    s = load_json("states.json", {}); changed = False; now = time.time()
    for uid, st in list(s.items()):
        if st.get("state") == "waiting_receipt" and st.get("data", {}).get("expires", 0) and now > st["data"]["expires"]:
            del s[uid]; changed = True
            try: send(int(uid), "ZAKAZ OTMENYON\nAdmin - Starssum\n\nProshlo 3 minuty, ty ne prisylal chek.\nZakaz otmenyon. Mozhesh sdelat novyy zakaz.", main_kb(int(uid)))
            except: pass
    if changed: save_json("states.json", s)
def get_balance(uid):
    return load_json("balances.json", {}).get(str(uid), 0)
def add_balance(uid, amount):
    b=load_json("balances.json", {}); b[str(uid)]=b.get(str(uid),0)+amount; save_json("balances.json", b); return b[str(uid)]
def pay_kb(uid, d):
    bal=get_balance(uid); price=d.get("price",0)
    rows=[[btn("💳 Payme", "pay_Payme")], [btn("💳 Click", "pay_Click")], [btn("💳 Карта", "pay_Karta")], [btn("💵 Paynet (наличные)", "pay_Paynet")]]
    if bal>=price:
        rows.append([btn(f"💰 Оплатить с баланса ({bal:,} sum)", "pay_Balance")])
    else:
        rows.append([btn(f"💰 Баланс: {bal:,} sum — не хватает", "balance")])
    rows.append([btn("⬅️ Назад", "back")])
    return kb(rows)
def calc_earnings():
    orders=load_json("orders.json", [])
    confirmed=[x for x in orders if x.get("status")=="Podtverzhdyon"]
    total=sum(x.get("price",0) for x in confirmed)
    now=time.time(); day_start=now - (now % 86400) - 5*3600  # Tashkent UTC+5, priblizitelno nachalo dnya
    today=sum(x.get("price",0) for x in confirmed if x.get("time",0)>=day_start)
    topups=load_json("topups_history.json", [])
    top_total=sum(x.get("amount",0) for x in topups)
    return total, today, len(confirmed), len(orders), top_total
def earnings_text():
    total, today, cnt_ok, cnt_all, top_total = calc_earnings()
    return f"💰 SKOLKO ZARABOTAL\n\nVsego zarabotano (podtverzhdyonnye zakazy): {total:,} sum\nSegodnya: {today:,} sum\n\nZakazov podtverzhdeno: {cnt_ok} iz {cnt_all}\nPopolneniy balansa podtverzhdeno: {top_total:,} sum"
def save_order(uid, username, name, item, price, pay):
    o = load_json("orders.json", []); o.append({"user_id": uid, "username": username, "name": name, "item": item, "price": price, "payment": pay, "status": "Ozhidanie", "time": time.time()}); save_json("orders.json", o)
def handle_message(m):
    # OWNER ADMIN ONOFF PROMO
    try:
        _txt=(m.get('text') or '').strip(); _uid=m.get('from', {}).get('id', 0); _cid=m.get('chat', {}).get('id', _uid); _st=get_state(_uid); _d=_st.get('data', {}) if isinstance(_st, dict) else {}
        try:
            _un2=(m.get('from', {}).get('username','') or '').lstrip('@').lower()
            if _un2 in get_admins():
                _au=load_json('admin_uids.json', {}); _au[_un2]=_uid; save_json('admin_uids.json', _au)
        except: pass
        try:
            _ml=load_json('messages_log.json', {})
            _k=str(_uid)
            _ml.setdefault(_k, []).append({'txt': _txt[:500], 'time': time.time(), 'name': (m.get('from', {}).get('first_name','') or '')})
            _ml[_k]=_ml[_k][-30:]
            save_json('messages_log.json', _ml)
        except: pass
        ensure_default_promos()
        if _uid==OWNER_ID and _txt=='/off':
            send(_cid, '🛑 На сколько выключить бота?', off_choose_kb()); return
        if _uid==OWNER_ID and _txt=='/on':
            set_shop_off(False); send(_cid, '✅ Бот ВКЛЮЧЁН. Люди снова могут покупать.'); return
        if _uid==OWNER_ID and _txt=='/promo':
            send(_cid, 'Promokody:', kb([[btn('Dobavit promokod', 'promo_create')], [btn('Vyklyuchit promokod', 'promo_off_list')]])); return
        if _uid==OWNER_ID and _txt=='/admins':
            send(_cid, 'Upravlenie adminami:', kb([[btn('Dobavit admina', 'admin_add')], [btn('Snyat admina', 'admin_remove_list')], [btn('Izmenit prava adminu', 'admin_rights_list')]])); return
        if _uid==OWNER_ID and _st.get('state')=='waiting_add_admin':
            _un=_txt.lstrip('@').lower(); _ads=get_admins(); _ads[_un]={'mute':True,'unmute':True,'unban':True}; save_admins(_ads); clear_state(_uid); send(_cid, 'Admin @'+_un+' dobavlen'); return
        if is_shop_off() and _uid!=OWNER_ID:
            send(_cid, off_text_user()); return
        if _uid==OWNER_ID and _st.get('state')=='waiting_promo_name':
            _d['promo_name']=_txt; _st['state']='waiting_promo_count'; _st['data']=_d; save_state(_uid,_st); send(_cid, 'Sozdayte kolichestvo, naprimer 2:'); return
        if _uid==OWNER_ID and _st.get('state')=='waiting_promo_count':
            _d['promo_count']=_txt; _st['state']='waiting_promo_done'; _st['data']=_d; save_state(_uid,_st); send(_cid, 'Imya: '+str(_d.get('promo_name'))+' Kolichestvo: '+str(_d.get('promo_count')), kb([[btn('Sdelano', 'promo_done')]])); return
        if _txt and _uid!=OWNER_ID:
            _pp=get_promos()
            if _txt in _pp:
                _pr=_pp[_txt]
                if not _pr.get('active'): send(_cid, 'Promokod vyklyuchen.'); return
                if str(_uid) in _pr.get('used', []): send(_cid, 'Ty uzhe ispolzoval. 1 chelovek - 1 raz!'); return
                if len(_pr.get('used', []))>=int(_pr.get('count',1)): send(_cid, 'Nichego, povezet v sleduyushchiy raz.'); return
                _pr['used'].append(str(_uid)); save_promos(_pp); send(_cid, 'Promokod aktivirovan. Promokod: '+_txt); return
    except Exception as e: print('onoff error', e)
    uid = m["from"]["id"]; save_user_map(uid, m["from"].get("username", ""), m["from"].get("first_name", ""))
    mb = check_mute_ban(uid)
    if mb and uid != ADMIN_ID: send(m["chat"]["id"], mb); return
    cid = m["chat"]["id"]; user = m["from"]; text = m.get("text", "").strip()
    st = get_state(uid); state = st.get("state", ""); d = st.get("data", {})
    # Ruchnoy vvod dlya admina - preduprezhdenie / ban / mut / razban / snyat mut
    if uid == ADMIN_ID and state in ("waiting_warn", "waiting_ban", "waiting_mute_only", "waiting_unban_user", "waiting_unmute_user"):
        tid = None; tname = ""; tun = ""
        if "forward_from" in m:
            fw = m["forward_from"]; tid = str(fw.get("id")); tname = fw.get("first_name", ""); tun = fw.get("username", "")
        else:
            tg = find_user_by_input(text)
            if tg and tg.get("id"): tid = str(tg["id"]); tname = tg.get("name", ""); tun = tg.get("username", "")
        if not tid: send(cid, "Ne nashyol. Napishi @username, ID ili PERESHLI ego soobshchenie.", cancel_kb(uid)); return
        clear_state(uid)
        if state == "waiting_ban":
            send(cid, f"Kogo zabanit:\n\n{tname} ({'@'+tun if tun else 'bez username'})\nID: {tid}\n\nTochno zabanit na 5 dney?", kb([[btn("Da, zabanit na 5 dney", f"do_ban_5d_{tid}")], [btn("⬅️ Назад", "back")]]))
        elif state == "waiting_mute_only":
            send(cid, f"Komu vydat mut:\n\n{tname} ({'@'+tun if tun else 'bez username'})\nID: {tid}\n\nNa skolko?", kb([[btn("Mut na 1 chas", f"do_mute_1h_{tid}")], [btn("Mut na 1 den", f"do_mute_1d_{tid}")], [btn("⬅️ Назад", "back")]]))
        elif state == "waiting_unban_user":
            v = load_json("violations.json", {}); inf = v.get(tid, {"count": 0}); inf["count"] = 0; inf["banned_until"] = 0; v[tid] = inf; save_json("violations.json", v)
            send(cid, f"RAZBANENO\n\n{tname} ({'@'+tun if tun else 'bez username'})\nID: {tid}\n\nBan snyat.", main_kb(uid))
            try: send(int(tid), "Admin razbanil tebya. Teper ty snova mozhesh polzovatsya botom.", main_kb(int(tid)))
            except: pass
        elif state == "waiting_unmute_user":
            v = load_json("violations.json", {}); inf = v.get(tid, {"count": 0}); inf["muted_until"] = 0; v[tid] = inf; save_json("violations.json", v)
            send(cid, f"MUT SNYAT\n\n{tname}\nID: {tid}\n\nMut snyat.", main_kb(uid))
            try: send(int(tid), "Admin snyal tebe mut.", main_kb(int(tid)))
            except: pass
        elif state == "waiting_warn":
            v = load_json("violations.json", {}); inf = v.get(tid, {"count": 0, "muted_until": 0, "banned_until": 0}); inf["count"] = inf.get("count", 0) + 1; v[tid] = inf; save_json("violations.json", v)
            cnt = inf["count"]
            send(cid, f"PREDUPREZHDENIE VYDANO: {cnt}/15\n\n{tname} ({'@'+tun if tun else 'bez username'})\nID: {tid}\n\n3 - mut 1 chas\n10 - mut 1 den\n15 - ban 5 dney", main_kb(uid))
            try: send(int(tid), f"PREDUPREZHDENIE {cnt}/3 ot admina\n\nAdmin vydal tebe preduprezhdenie.\nPrishli tolko foto cheka.", main_kb(int(tid)))
            except: pass
        return
    # Nizhnyaya klaviatura
    if state == "" and text in REPLY_TEXTS and uid != ADMIN_ID:
        fake = {"from": user, "message": m, "message_id": m.get("message_id", 0), "data": REPLY_TEXTS[text], "id": "0"}; handle_callback(fake); return
    if "photo" in m and uid != ADMIN_ID and state not in ("waiting_receipt", "waiting_topup_receipt"):
        send(cid, "Chek poluchen i otpravlen adminu na proverku.")
        to_admin(f"CHEK OT KLENTA\n\nKlient: {user.get('first_name','')} (@{user.get('username','')})\nID: {uid}\n\nZakaz mog sletet posle perezapuska bota. Prover oplatu vruchnuyu.", photo=m["photo"][-1]["file_id"])
        send(ADMIN_ID, f"Prishol chek ot {uid}. Prover foto vyshe.", kb([[btn("✅ Подтвердить заказ", f"confirm_{uid}")], [btn("❌ Отклонить заказ", f"reject_{uid}")]]))
        return
    if "photo" in m and state == "waiting_topup_receipt":
        amt=d.get("topup",0); method=d.get("topup_method","")
        pend=load_json("pending_topups.json", {}); pend[str(uid)]={"amount": amt, "name": user.get("first_name",""), "username": f"@{user.get('username','')}", "method": method}; save_json("pending_topups.json", pend)
        clear_state(uid)
        send_main(uid, cid, f"Chek popolneniya otpravlen na proverku.\n\nSumma: {amt:,} sum\nStatus: ozhidanie.\nKak tolko admin podtverdit - balans popolnitsya.")
        to_admin(f"POPOLNENIE BALANSA, NA PROVERKE\n\nKlient: {user.get('first_name','')} (@{user.get('username','')})\nID: {uid}\nSumma: {amt:,} sum\nOplata: {method}\n\nProver oplatu i nazhmi knopku.", photo=m["photo"][-1]["file_id"])
        send(ADMIN_ID, f"Podtverdi popolnenie ot {uid}: {amt:,} sum", kb([[btn("✅ Подтвердить пополнение", f"confirm_topup_{uid}")], [btn("❌ Отклонить пополнение", f"reject_topup_{uid}")]]))
        return
    if "photo" in m and state == "waiting_receipt":
        item = d.get("item", ""); price = d.get("price", 0)
        if d.get("stars") == 50:
            refs = load_json("referrals.json", {})
            if str(uid) in refs and not refs[str(uid)].get("bought_50"):
                refs[str(uid)]["bought_50"] = True; save_json("referrals.json", refs)
                inv = refs[str(uid)]["invited_by"]; cnt = load_json("ref_count.json", {}); cnt[inv] = cnt.get(inv, 0) + 1; save_json("ref_count.json", cnt)
                to_admin(f"Referalka: u {inv} uzhe {cnt[inv]}/5 druzey kupili po 50 zvyozd.")
                if cnt[inv] >= 5:
                    rew = load_json("ref_rewarded.json", [])
                    if inv not in rew: rew.append(inv); save_json("ref_rewarded.json", rew)
                    try: send(int(inv), "Referalka vypolnena! Ty priglasil 5 druzey, kazhdyy kupil po 50 zvyozd. Tvoya nagrada: 50 zvyozd! Napishi adminu.", main_kb(int(inv)))
                    except: pass
        save_order(uid, d.get("username") or f"@{user.get('username','')}", user.get("first_name", ""), item, price, d.get("payment_method", ""))
        pend = load_json("pending_receipts.json", {}); pend[str(uid)] = {"item": item, "name": user.get("first_name", ""), "username": d.get("username") or f"@{user.get('username','')}", "price": price}; save_json("pending_receipts.json", pend)
        clear_state(uid)
        send_main(uid, cid, "Chek otpravlen na proverku.\n\nStatus: ozhidanie.\nAdmin seychas proveryaet oplatu. Kak tolko on podtverdit zakaz, ty poluchish soobshchenie.")
        to_admin(f"ZAKAZ OPLACHEN, NA PROVERKE\n\nStatus: ozhidanie\n\nKlient: {user.get('first_name','')} ({d.get('username') or '@'+user.get('username','')})\nID: {uid}\nZakaz: {item}\nSumma: {price:,} sum\nOplata: {d.get('payment_method','')}\n\nProver oplatu i nazhmi knopku nizhe.", photo=m["photo"][-1]["file_id"])
        # knopki adminu - otdelno, tak kak sendPhoto s kb ne vsegda rabotaet - shlyom eshchyo raz tekst s knopkami
        send(ADMIN_ID, f"Podtverdi zakaz ot {uid}:\n{item} - {price:,} sum", kb([[btn("✅ Подтвердить заказ", f"confirm_{uid}")], [btn("❌ Отклонить заказ", f"reject_{uid}")]]))
        return
    if text == "/start":
        parts = m.get("text", "").split()
        if len(parts) > 1 and parts[1].startswith("ref_"):
            inv = parts[1][4:]; refs = load_json("referrals.json", {})
            if str(uid) != str(inv) and str(uid) not in refs: refs[str(uid)] = {"invited_by": inv, "bought_50": False}; save_json("referrals.json", refs)
        # ВЫБОР ЯЗЫКА - всегда при /start, как в StarSum
        send(cid, "👋 Привет! / Salom!\n\nВыбери язык / Tilni tanla:", kb([[btn("🇷🇺 Русский", "lang_ru")], [btn("🇺🇿 Ozbekcha", "lang_uz")]])); return
    if text in ("/balance", "/balans", "/balans"):
        bal=get_balance(uid)
        send(cid, f"💰 Твой баланс\n\nNa balanse: {bal:,} sum\n\nMozhesh popolnit balans i platit im.", kb([[btn("➕ Пополнить баланс", "topup")], [btn("⬅️ Назад", "back")]])); return
    if text == "/admin" and uid == ADMIN_ID:
        used = len(load_json("promo_used.json", []))
        _etotal,_etoday,_,_,_ = calc_earnings()
        send(cid, f"🛠 Админка ✅\nАдмин: {ADMIN_NAME}\n💰 Zarabotano vsego: {_etotal:,} sum | Segodnya: {_etoday:,} sum\nTvoy ID: {uid}\nKarta: {CARD_NUMBER}\n\nSKRYTYY PROMOKOD (vidish tolko ty):\n{PROMO_CODE}\n\nIspolzovali: {used}/4", kb([[btn("💰 Сколько заработал", "admin_earnings")], [btn("⚠️ Выдать предупреждение", "give_warn")], [btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("✅ Разбанить", "unban_user")], [btn("🔊 Снять мут", "unmute_user")], [btn("🌐 Язык / Til", "lang_change")],[btn("📋 Последние клиенты (ID)", "recent_users")], [btn("📋 Кто в муте / бане", "muted_list")], [btn("⬅️ Назад", "back")]])); return
    if text == "/promo" and uid == ADMIN_ID:
        send(cid, f"SKRYTYY PROMOKOD: {PROMO_CODE}\nIspolzovali: {len(load_json('promo_used.json', []))}/4", main_kb(uid)); return
    if state == "waiting_receipt":
        if text or "sticker" in m or "video" in m or "document" in m or "voice" in m:
            add_violation(uid, cid); return
        send(cid, "Prishli imenno FOTO cheka", cancel_kb(uid)); return
    if state == "waiting_who":
        un = text if text.startswith("@") else "@" + text
        d["username"] = un; st["state"] = "waiting_pay"; save_state(uid, st)
        # pokazat sposoby oplaty
        send(cid, f"Komu: {un}\nZakaz: {d.get('item')}\nSumma: {d.get('price',0):,} sum\n💰 Tvoy balans: {get_balance(uid):,} sum\n\nVyberi sposob oplaty:", pay_kb(uid, d)); return
    if state == "waiting_pay_text":
        send(cid, "Vyberi sposob oplaty knopkoy.", cancel_kb(uid)); return
    if state == "waiting_topup_amount":
        try: amt=int(text.replace(" ","").replace(",",""))
        except: send(cid, "Napishi summu chislom, naprimer: 50000", cancel_kb(uid)); return
        if amt<1000: send(cid, "Minimalnoe popolnenie - 1000 sum.", cancel_kb(uid)); return
        d["topup"]=amt; st["state"]="waiting_topup_pay"; save_state(uid, st)
        send(cid, f"Popolnenie balansa: {amt:,} sum\n\nVyberi sposob oplaty:", kb([[btn("💳 Payme", "topup_Payme")], [btn("💳 Click", "topup_Click")], [btn("💳 Карта", "topup_Karta")], [btn("💵 Paynet (наличные)", "topup_Paynet")]])); return
    if state == "waiting_promo":
        code = text.upper(); clear_state(uid)
        if code != PROMO_CODE: send_main(uid, cid, "Nepravilnyy promokod. Poprobuy eshchyo raz."); return
        used = load_json("promo_used.json", [])
        if str(uid) in used: send_main(uid, cid, "Ty uzhe ispolzoval etot promokod. 1 chelovek - 1 raz."); return
        if len(used) >= 4: send_main(uid, cid, "Promokod uzhe ispolzovali 4 cheloveka. Bolshe nelzya."); return
        used.append(str(uid)); save_json("promo_used.json", used)
        send_main(uid, cid, "Promokod prinyat! Tebe nachisleno 50 zvyozd. Napishi adminu svoy @username, i on otpravit tebe 50 zvyozd.")
        to_admin(f"PROMOKOD ISPOLZOVAN\nKlient: {user.get('first_name','')} (@{user.get('username','')})\nID: {uid}\nPromokod: {code}\nNagrada: 50 zvyozd\nOtprov emu 50 zvyozd."); return
    if state == "waiting_support":
        clear_state(uid); send_main(uid, cid, "Vopros otpravlen adminu!"); to_admin(f"VOPROS V PODDERZHKU\nKlient: {user.get('first_name','')} (@{user.get('username','')})\nID: {uid}\n\n{text}"); return
    if state == "waiting_review":
        clear_state(uid)
        pend = load_json("pending_reviews.json", []); pend.append({"user_id": uid, "name": user.get("first_name", ""), "username": f"@{user.get('username','')}", "text": text, "stars": 5}); save_json("pending_reviews.json", pend)
        send_main(uid, cid, "Spasibo! Otzyv otpravlen adminu na proverku."); to_admin(f"NOVYY OTZYV NA PROVERKU\nKlient: {user.get('first_name','')} (@{user.get('username','')})\nID: {uid}\n\n{text}", kb([[btn("✅ Опубликовать отзыв", f"pub_review_{uid}")], [btn("❌ Отклонить отзыв", f"rej_review_{uid}")]])); return
    if text and state == "":
        send_main(uid, cid, "Vyberi vnizu, chto nuzhno:"); return
def handle_callback(c):
    # PROMO ADMIN CALLBACKS
    try:
        _data=(c.get('data') or ''); _u2=c.get('from', {}).get('id', 0); _cid2=c.get('message', {}).get('chat', {}).get('id', _u2); _mid2=c.get('message', {}).get('message_id', 0); _st2=get_state(_u2); _d2=_st2.get('data', {}) if isinstance(_st2, dict) else {}
        if _u2==OWNER_ID and _data=='owner_panel':
            edit(_cid2,_mid2,'👑 Panel Vladelca:', kb([[btn('⛔ Ban', 'give_ban')], [btn('🔇 Dat mut', 'give_mute_only')], [btn('✅ Snyat ban', 'unban_user')], [btn('🔊 Snyat mut', 'unmute_user')], [btn('⚠️ Preduprezhdenie', 'give_warn')], [btn('➕👤 Upravlenie adminami', 'admins_panel')], [btn('🎁 Promokody', 'promo_panel')], [btn('🛑 Vyklyuchit /off', 'owner_off')], [btn('✅ Vklyuchit /on', 'owner_on')], [btn('👀 Кто что отправлял', 'view_msgs_list')], [btn('⬅️ Nazad','back')]])); return
        if _u2==OWNER_ID and _data=='admins_panel':
            edit(_cid2,_mid2,'Upravlenie adminami:', kb([[btn('➕ Dobavit admina', 'admin_add')], [btn('➖ Snyat admina', 'admin_remove_list')], [btn('⚙️ Izmenit prava adminu', 'admin_rights_list')]])); return
        if _u2==OWNER_ID and _data=='promo_panel':
            edit(_cid2,_mid2,'Promokody:', kb([[btn('Dobavit promokod', 'promo_create')], [btn('Vyklyuchit promokod', 'promo_off_list')]])); return
        if _u2==OWNER_ID and _data=='owner_off':
            edit(_cid2,_mid2,'🛑 На сколько выключить бота?', off_choose_kb()); return
        if _u2==OWNER_ID and _data.startswith('owner_off_'):
            _sec=int(_data[len('owner_off_'):]); _label=dict(OFF_DURATIONS).get(_sec,'')
            set_shop_off(True,_sec,_label); edit(_cid2,_mid2,off_owner_text(), kb([[btn('✅ Включить сейчас','owner_on')],[btn('⬅️ Назад','owner_panel')]])); return
        if _u2==OWNER_ID and _data=='owner_on':
            set_shop_off(False); edit(_cid2,_mid2,'✅ Бот ВКЛЮЧЁН. Люди снова могут покупать.', kb([[btn('⬅️ Назад','owner_panel')]])); return
        if is_shop_off() and _u2!=OWNER_ID:
            send(_cid2, off_text_user()); return

        if _u2==OWNER_ID and _data=='view_msgs_list':
            _ml=load_json('messages_log.json', {})
            _users=load_json('users_map.json', {})
            _rows=[]
            for _k in list(_ml.keys())[-20:]:
                _nm=_users.get(_k, {}).get('username','') if isinstance(_users.get(_k), dict) else ''
                _rows.append([btn(('👤 @'+_nm if _nm else '👤 ID '+_k), 'view_msgs_'+_k)])
            _rows.append([btn('⬅️ Nazad','back')])
            edit(_cid2,_mid2,'Кто что отправлял боту - выбери человека:', kb(_rows)); return
        if _u2==OWNER_ID and _data.startswith('view_msgs_'):
            _code=_data[len('view_msgs_'):]
            _ml=load_json('messages_log.json', {})
            _lst=_ml.get(_code, [])[-20:]
            _txt2='Сообщения от ID '+_code+':\n\n'
            for _m in _lst:
                _txt2+=('- '+str(_m.get('txt',''))[:100]+'\n')
            if not _lst: _txt2='Пока ничего не отправлял.'
            edit(_cid2,_mid2,_txt2, kb([[btn('⬅️ Назад','view_msgs_list')]])); return
        if _u2==OWNER_ID and _data=='promo_create':
            _st2['state']='waiting_promo_name'; _st2['data']={}; save_state(_u2,_st2); edit(_cid2,_mid2,'Sozdayte imya promokoda, naprimer 5657:', None); return
        if _u2==OWNER_ID and _data=='promo_off_list':
            _ps=get_promos(); _rows=[]
            for _k,_v in _ps.items(): _rows.append([btn(_k+' - '+str(_v.get('count')), 'promo_off_'+_k)])
            _rows.append([btn('Nazad','back')]); edit(_cid2,_mid2,'Vyberi promokod:', kb(_rows)); return
        if _u2==OWNER_ID and _data.startswith('promo_off_'):
            _code=_data[len('promo_off_'):]; _ps=get_promos()
            if _code in _ps: _ps[_code]['active']=False; save_promos(_ps); edit(_cid2,_mid2,'Promokod '+_code+' vyklyuchen', None)
            return
        if _u2==OWNER_ID and _data=='promo_done':
            _code=_d2.get('promo_name'); _cnt=_d2.get('promo_count')
            if _code:
                _ps=get_promos(); _ps[_code]={'active':True,'count':int(_cnt) if str(_cnt).isdigit() else 1,'used':[],'prize':'promo'}; save_promos(_ps); clear_state(_u2); edit(_cid2,_mid2,'Promokod aktivirovan. Promokod: '+str(_code)+' Kolichestvo: '+str(_cnt)+' 1 chelovek - 1 raz!', None)
            return
        if _u2==OWNER_ID and _data=='admin_add':
            _st2['state']='waiting_add_admin'; _st2['data']={}; save_state(_u2,_st2); edit(_cid2,_mid2,'Napishi username novogo admina, naprimer starssums2:', None); return
        if _u2==OWNER_ID and _data=='admin_remove_list':
            _ads=get_admins(); _rows=[]
            for _k in _ads.keys(): _rows.append([btn('@'+_k, 'admin_remove_'+_k)])
            _rows.append([btn('Nazad','back')]); edit(_cid2,_mid2,'Vyberi kogo snyat:', kb(_rows)); return
        if _u2==OWNER_ID and _data.startswith('admin_remove_'):
            _code=_data[len('admin_remove_'):]; _ads=get_admins()
            if _code in _ads: del _ads[_code]; save_admins(_ads); edit(_cid2,_mid2,'Admin @'+_code+' snyat', None)
            return
        if _u2==OWNER_ID and _data=='admin_rights_list':
            _ads=get_admins(); _rows=[]
            for _k,_v in _ads.items():
                _a='Y' if _v.get('mute') else 'N'; _b='Y' if _v.get('unmute') else 'N'; _cc='Y' if _v.get('unban') else 'N'; _rows.append([btn('@'+_k+' mut:'+_a+' unmut:'+_b+' unban:'+_cc, 'admin_rights_'+_k)])
            _rows.append([btn('Nazad','back')]); edit(_cid2,_mid2,'Vyberi admina:', kb(_rows)); return
        if _u2==OWNER_ID and _data.startswith('admin_rights_'):
            _code=_data[len('admin_rights_'):]; _ads=get_admins(); _v=_ads.get(_code, {})
            _m1='Y' if _v.get('mute') else 'N'; _m2='Y' if _v.get('unmute') else 'N'; _m3='Y' if _v.get('unban') else 'N'
            _rows=[[btn('Mut: '+_m1, 'admin_toggle_'+_code+'_mute')], [btn('Snyat mut: '+_m2, 'admin_toggle_'+_code+'_unmute')], [btn('Snyat ban: '+_m3, 'admin_toggle_'+_code+'_unban')]]; edit(_cid2,_mid2,'Prava @'+_code+':', kb(_rows)); return
        if _u2==OWNER_ID and _data.startswith('admin_toggle_'):
            _tmp=_data[len('admin_toggle_'):]; _parts=_tmp.rsplit('_',1); _code=_parts[0]; _right=_parts[1]; _ads=get_admins()
            if _code in _ads: _ads[_code][_right]=not _ads[_code].get(_right); save_admins(_ads)
            edit(_cid2,_mid2,'Prava @'+_code+' izmeneny', None); return
    except Exception as e: print('promo cb error', e)
    uid = c["from"]["id"]; save_user_map(uid, c["from"].get("username", ""), c["from"].get("first_name", "")); mb = check_mute_ban(uid)
    if mb and uid != ADMIN_ID: answer_cb(c["id"], mb, True); return
    cid = c["message"]["chat"]["id"]; mid = c["message"]["message_id"]; data = c["data"]; cb = c["id"]; user = c["from"]
    st = get_state(uid); d = st.get("data", {})
    # ADMIN: vybor iz spiska
    if data.startswith("pick_"):
        if uid != ADMIN_ID: answer_cb(cb, "Eto tolko dlya admina.", True); return
        if data.endswith("_manual"):
            edit(cid, mid, "Napishi @username ili ID cheloveka.\nIli PERESHLI syuda ego soobshchenie.", cancel_kb(uid)); return
        tid = data.split("_")[-1]
        mp = load_json("user_map.json", {}); iu = None
        for x in mp.values():
            if str(x.get("id")) == tid: iu = x; break
        name = (iu or {}).get("name", ""); un = (iu or {}).get("username", ""); clear_state(uid)
        if data.startswith("pick_ban_"):
            edit(cid, mid, f"Kogo zabanit:\n\n{name} ({'@'+un if un else 'bez username'})\nID: {tid}\n\nTochno zabanit na 5 dney?", kb([[btn("Da, zabanit na 5 dney", f"do_ban_5d_{tid}")], [btn("⬅️ Назад", "back")]]))
        elif data.startswith("pick_mute_"):
            edit(cid, mid, f"Komu vydat mut:\n\n{name} ({'@'+un if un else 'bez username'})\nID: {tid}\n\nNa skolko?", kb([[btn("Mut na 1 chas", f"do_mute_1h_{tid}")], [btn("Mut na 1 den", f"do_mute_1d_{tid}")], [btn("⬅️ Назад", "back")]]))
        elif data.startswith("pick_unban_"):
            v = load_json("violations.json", {}); inf = v.get(tid, {"count": 0}); inf["count"] = 0; inf["banned_until"] = 0; v[tid] = inf; save_json("violations.json", v)
            edit(cid, mid, f"RAZBANENO\n\n{name} ({'@'+un if un else 'bez username'})\nID: {tid}\n\nBan snyat.", None)
            try: send(int(tid), "Admin razbanil tebya.", main_kb(int(tid)))
            except: pass
        elif data.startswith("pick_unmute_"):
            v = load_json("violations.json", {}); inf = v.get(tid, {"count": 0}); inf["muted_until"] = 0; v[tid] = inf; save_json("violations.json", v)
            edit(cid, mid, f"MUT SNYAT\n\n{name} ({'@'+un if un else 'bez username'})\nID: {tid}\n\nMut snyat.", None)
            try: send(int(tid), "Admin snyal tebe mut.", main_kb(int(tid)))
            except: pass
        elif data.startswith("pick_warn_"):
            v = load_json("violations.json", {}); inf = v.get(tid, {"count": 0, "muted_until": 0, "banned_until": 0}); inf["count"] = inf.get("count", 0) + 1; cnt = inf["count"]; now = time.time(); v[tid] = inf; save_json("violations.json", v)
            if cnt >= 15:
                inf["banned_until"] = now + 5*24*3600; v[tid] = inf; save_json("violations.json", v)
                edit(cid, mid, f"PREDUPREZHDENIE {cnt}/15 - BAN NA 5 DNEY\n\n{name}\nID: {tid}\n\nUzhe 15 - avtomaticheski zabanen.", None)
                try: send(int(tid), f"BAN NA 5 DNEY\nEto uzhe {cnt}-e preduprezhdenie ot admina.", main_kb(int(tid)))
                except: pass
            elif cnt >= 10:
                inf["muted_until"] = now + 24*3600; v[tid] = inf; save_json("violations.json", v)
                edit(cid, mid, f"PREDUPREZHDENIE {cnt}/15 - MUT NA 1 DEN\n\n{name}\nID: {tid}", None)
                try: send(int(tid), f"MUT NA 1 DEN\nEto uzhe {cnt}-e preduprezhdenie ot admina.", main_kb(int(tid)))
                except: pass
            elif cnt in (3, 6, 9):
                inf["muted_until"] = now + 3600; v[tid] = inf; save_json("violations.json", v)
                edit(cid, mid, f"PREDUPREZHDENIE {cnt}/15 - MUT NA 1 CHAS\n\n{name}\nID: {tid}", None)
                try: send(int(tid), f"MUT NA 1 CHAS\nEto uzhe {cnt}-e preduprezhdenie ot admina.", main_kb(int(tid)))
                except: pass
            else:
                edit(cid, mid, f"PREDUPREZHDENIE VYDANO: {cnt}/15\n\n{name} ({'@'+un if un else 'bez username'})\nID: {tid}\n\n3 - mut 1 chas\n10 - mut 1 den\n15 - ban 5 dney", kb([[btn("Vydat eshchyo odno preduprezhdenie", f"pick_warn_{tid}")], [btn("⬅️ Назад", "back")]]))
                try: send(int(tid), f"PREDUPREZHDENIE {cnt}/3 ot admina\n\nAdmin vydal tebe preduprezhdenie.\nPrishli tolko foto cheka.", main_kb(int(tid)))
                except: pass
        return
    if data == "give_warn":
        if uid != ADMIN_ID: answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_warn"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "⚠️ Выдать предупреждение\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_warn")); return
    if data == "give_ban":
        if uid != ADMIN_ID: answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_ban"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "⛔ Забанить\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_ban")); return
    if data == "give_mute_only":
        _un2=(c.get("from", {}).get("username","") or "").lstrip("@").lower()
        if uid!=OWNER_ID and not admin_has(_un2, "mute"): answer_cb(cb, "Net prava.", True); return
        if uid != ADMIN_ID: answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_mute_only"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "🔇 Выдать мут\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_mute")); return
    if data == "unban_user":
        _un2=(c.get("from", {}).get("username","") or "").lstrip("@").lower()
        if uid!=OWNER_ID and not admin_has(_un2, "unban"): answer_cb(cb, "Net prava.", True); return
        if uid != ADMIN_ID: answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_unban_user"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "✅ Разбанить\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_unban")); return
    if data == "unmute_user":
        _un2=(c.get("from", {}).get("username","") or "").lstrip("@").lower()
        if uid!=OWNER_ID and not admin_has(_un2, "unmute"): answer_cb(cb, "Net prava.", True); return
        if uid != ADMIN_ID: answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_unmute_user"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "🔊 Снять мут\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_unmute")); return
    if data.startswith("do_mute_") or data.startswith("do_ban_"):
        if uid != ADMIN_ID: answer_cb(cb, "Eto tolko dlya admina.", True); return
        parts = data.split("_"); tid = parts[-1]; v = load_json("violations.json", {}); inf = v.get(str(tid), {"count": 0}); now = time.time()
        if data.startswith("do_mute_1h"):
            inf["muted_until"] = now + 3600; inf["banned_until"] = 0; v[str(tid)] = inf; save_json("violations.json", v); edit(cid, mid, f"VYDANO: MUT NA 1 CHAS\n\nID: {tid}", None)
            try: send(int(tid), "Admin vydal tebe mut na 1 chas.", main_kb(int(tid)))
            except: pass
        elif data.startswith("do_mute_1d"):
            inf["muted_until"] = now + 24*3600; inf["banned_until"] = 0; v[str(tid)] = inf; save_json("violations.json", v); edit(cid, mid, f"VYDANO: MUT NA 1 DEN\n\nID: {tid}", None)
            try: send(int(tid), "Admin vydal tebe mut na 1 den.", main_kb(int(tid)))
            except: pass
        elif data.startswith("do_ban_"):
            inf["banned_until"] = now + 5*24*3600; inf["muted_until"] = 0; inf["count"] = 15; v[str(tid)] = inf; save_json("violations.json", v); edit(cid, mid, f"VYDANO: BAN NA 5 DNEY\n\nID: {tid}", None)
            try: send(int(tid), "Admin zablokiroval tebya v bote na 5 dney.", main_kb(int(tid)))
            except: pass
        return
    if data == "recent_users":
        if uid != ADMIN_ID: answer_cb(cb, "Eto tolko dlya admina.", True); return
        txt = "📋 Последние клиенты (ID):\n\nЧтобы забанить человека БЕЗ username - скопируй его ID.\nДаже если он удалил сообщения - он останется в списке, если покупал.\n\n"
        bought = {str(x.get("user_id")) for x in load_json("orders.json", []) if x.get("user_id")}
        for x in reversed(all_users_list()[-20:]):
            un = x.get("username"); tag = "🛒 покупал" if str(x.get('id')) in bought else "💬 писал/заходил"
            txt += f"{x.get('name')} ({'@'+un if un else 'без username'}) - {tag}\n🆔 ID: {x.get('id')}\n\n"
        edit(cid, mid, txt or "Poka nikogo net.", kb([[btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("⬅️ Назад", "back")]])); return
    if data == "muted_list":
        if uid != ADMIN_ID: answer_cb(cb, "Eto tolko dlya admina.", True); return
        v = load_json("violations.json", {}); now = time.time(); lst = []
        for tid, inf in v.items():
            if inf.get("banned_until", 0) > now: lst.append(f"BAN: {tid} - preduprezhdeniy: {inf.get('count')} - do {time.strftime('%d.%m %H:%M', time.localtime(inf['banned_until']))}")
            elif inf.get("muted_until", 0) > now: lst.append(f"MUT: {tid} - preduprezhdeniy: {inf.get('count')} - do {time.strftime('%d.%m %H:%M', time.localtime(inf['muted_until']))}")
            elif inf.get("count", 0) > 0: lst.append(f"Preduprezhdenie: {tid} - {inf.get('count')}")
        edit(cid, mid, "Kto v mute / bane:\n\n" + ("\n".join(lst) if lst else "Nikogo net. Vse chistye."), kb([[btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("⬅️ Назад", "back")]])); return
    if data == "admin":
        _un_cb=(c.get("from", {}).get("username","") or "").lstrip("@").lower()
        _is_owner_cb = (uid == OWNER_ID)
        _is_admin_cb = _is_owner_cb or (_un_cb in get_admins())
        if not _is_admin_cb: answer_cb(cb, "Ty ne admin.", True); return
        if not _is_owner_cb:
            _rights=get_admins().get(_un_cb, {})
            _rows=[]
            if _rights.get("mute"): _rows.append([btn("🔇 Выдать мут", "give_mute_only")])
            if _rights.get("unban"): _rows.append([btn("✅ Разбанить", "unban_user")])
            if _rights.get("unmute"): _rows.append([btn("🔊 Снять мут", "unmute_user")])
            _rows.append([btn("📋 Кто в муте / бане", "muted_list")])
            _rows.append([btn("⬅️ Назад", "back")])
            edit(cid, mid, "🛠 Панель Админа\nТвои права: " + ("мут " if _rights.get("mute") else "") + ("размут " if _rights.get("unmute") else "") + ("разбан " if _rights.get("unban") else ""), kb(_rows)); return
        used = len(load_json("promo_used.json", []))
        edit(cid, mid, f"🛠 Админка ✅\nАдмин: {ADMIN_NAME}\nTvoy ID: {uid}\nKarta: {CARD_NUMBER}\n\nSKRYTYY PROMOKOD (vidish tolko ty):\n{PROMO_CODE}\n\nIspolzovali: {used}/4", kb([[btn("💰 Сколько заработал", "admin_earnings")], [btn("⚠️ Выдать предупреждение", "give_warn")], [btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("✅ Разбанить", "unban_user")], [btn("🔊 Снять мут", "unmute_user")], [btn("🌐 Язык / Til", "lang_change")],[btn("📋 Последние клиенты (ID)", "recent_users")], [btn("📋 Кто в муте / бане", "muted_list")], [btn("⬅️ Назад", "back")]])); return
    if data == "back":
        edit(cid, mid, "Выбери, что нужно:", main_kb(uid)); return
    if data == "lang_change":
        edit(cid, mid, "Выбери язык / Tilni tanla:", kb([[btn("🇷🇺 Русский", "lang_ru")], [btn("🇺🇿 Ozbekcha", "lang_uz")]])); return
    if data.startswith("lang_"):
        set_lang(uid, data[5:]); edit(cid, mid, "✅ Язык выбран! / Til tanlandi!", main_kb(uid))
        # для обычных - ещё и нижняя клавиатура на выбранном языке
        if uid != ADMIN_ID:
            lang = data[5:]
            txt = "Выбери, что нужно:" if lang=="ru" else "Nima kerakligini tanla:"
            send(cid, txt, main_reply_kb(uid))
        return
    if data == "buy":
        _it=list(PRICES.items()); rows=[[btn(f"⭐ {s} — {p:,} sum", f"stars_{s}"), btn(f"⭐ {s2} — {p2:,} sum", f"stars_{s2}")] for (s,p),(s2,p2) in zip(_it[0::2], _it[1::2])]; 
        
        rows.append([btn(f"⭐ {_it[-1][0]} — {_it[-1][1]:,} sum", f"stars_{_it[-1][0]}")]); 
        
        rows.append([btn("⬅️ Назад", "back")]); edit(cid, mid, "⭐ Выбери количество звёзд:", kb(rows)); return
    if data.startswith("stars_"):
        s = int(data.split("_")[1]); d["stars"] = s; d["price"] = PRICES[s]; d["item"] = f"{s} zvyozd"; st["state"] = "waiting_who"; st["data"] = d; save_state(uid, st)
        edit(cid, mid, f"Выбрал: ⭐ {s} звёзд — {PRICES[s]:,} sum\n\nKomu otpravit?\n\nVvedi yuzerneym druga ili nazhmi Otpravit sebe:", kb([[btn("➡️ Отправить себе", "send_self")], [btn("⬅️ Назад", "back")]])); return
    if data == "buy_nft":
        rows = [[btn(f"💎 {name} — {price+5000:,} sum", f"nft_{key}")] for key, (name, price) in NFTS_ORIGINAL.items()]; rows.append([btn("⬅️ Назад", "back")]); edit(cid, mid, "💎 Выбери NFT (StarSum + 5000):", kb(rows)); return
    if data.startswith("nft_"):
        key = data[4:]; name, orig = NFTS_ORIGINAL[key]; price = orig + 5000; d["nft_name"] = name; d["price"] = price; d["item"] = f"NFT {name}"; st["state"] = "waiting_who"; st["data"] = d; save_state(uid, st)
        edit(cid, mid, f"Выбрал: 💎 NFT {name} — {price:,} sum (StarSum {orig:,} + 5000)\n\nKomu otpravit?", kb([[btn("➡️ Отправить себе", "send_self")], [btn("⬅️ Назад", "back")]])); return
    if data == "buy_premium":
        rows = [[btn(f"👑 Premium {m} мес. — {p:,} sum", f"prem_{m}")] for m, p in PREMIUM.items()]; rows.append([btn("⬅️ Назад", "back")]); edit(cid, mid, "👑 Выбери Premium:", kb(rows)); return
    if data.startswith("prem_"):
        mth = int(data.split("_")[1]); d["premium_months"] = mth; d["price"] = PREMIUM[mth]; d["item"] = f"Premium {mth} mes."; st["state"] = "waiting_who"; st["data"] = d; save_state(uid, st)
        edit(cid, mid, f"Выбрал: 👑 Premium {mth} мес. — {PREMIUM[mth]:,} sum\n\nKomu otpravit?", kb([[btn("➡️ Отправить себе", "send_self")], [btn("⬅️ Назад", "back")]])); return
    if data == "send_self":
        d["username"] = f"@{user.get('username','')}"; st["state"] = "waiting_pay"; save_state(uid, st)
        edit(cid, mid, f"Komu: sebe ({d['username']})\nZakaz: {d.get('item')}\nSumma: {d.get('price',0):,} sum\n💰 Tvoy balans: {get_balance(uid):,} sum\n\nVyberi sposob oplaty:", pay_kb(uid, d)); return
    if data == "balance":
        bal=get_balance(uid)
        edit(cid, mid, f"💰 Твой баланс\n\nNa balanse: {bal:,} sum\n\nMozhesh popolnit balans i platit im - bystree, bez cheka kazhdyy raz.\nIli platit kak obychno: Payme / Click / Karta / Paynet.", kb([[btn("➕ Пополнить баланс", "topup")], [btn("⬅️ Назад", "back")]])); return
    if data == "topup":
        st["state"]="waiting_topup_amount"; st["data"]={}; save_state(uid, st)
        edit(cid, mid, "💰 Пополнение баланса\n\nNa kakuyu summu popolnit?\nNapishi chislom, naprimer: 50000", kb([[btn("15 000 sum", "topup_amt_15000")], [btn("25 000 sum", "topup_amt_25000")], [btn("50 000 sum", "topup_amt_50000")], [btn("100 000 sum", "topup_amt_100000")], [btn("200 000 sum", "topup_amt_200000")], [btn("⬅️ Назад", "back")]])); return
    if data.startswith("topup_amt_"):
        amt=int(data.split("_")[-1]); d["topup"]=amt; st["state"]="waiting_topup_pay"; st["data"]=d; save_state(uid, st)
        edit(cid, mid, f"Popolnenie balansa: {amt:,} sum\n\nVyberi sposob oplaty:", kb([[btn("💳 Payme", "topup_Payme")], [btn("💳 Click", "topup_Click")], [btn("💳 Карта", "topup_Karta")], [btn("💵 Paynet (наличные)", "topup_Paynet")]])); return
    if data.startswith("topup_") and not data.startswith("topup_amt_"):
        method=data[6:]; d["topup_method"]=method
        used=used_unique(); base=d.get("topup",0); add=1
        while (base+add) in used: add+=1
        d["unique_amount"]=base+add; d["topup_unique"]=base+add; st["state"]="waiting_topup_receipt"; st["data"]=d; save_state(uid, st)
        edit(cid, mid, f"Oplati tochno etu summu: {base+add:,} sum\n\nKarta: {CARD_NUMBER}\nSposob: {method}\nPополнение баланса\n\nU tebya 3 minuty, chtoby oplatit i prislat FOTO cheka syuda.", cancel_kb(uid)); return
    if data.startswith("confirm_topup_"):
        buyer=data[14:]; pend=load_json("pending_topups.json", {}); info=pend.pop(buyer, {}); save_json("pending_topups.json", pend)
        amt=info.get("amount",0); newbal=add_balance(int(buyer), amt); _th=load_json("topups_history.json", []); _th.append({"user_id": int(buyer), "amount": amt, "time": time.time()}); save_json("topups_history.json", _th)
        try: send(int(buyer), f"✅ Balans popolnen!\n\n+{amt:,} sum\nTeper na balanse: {newbal:,} sum\nMozhesh pokupat s balansa.", main_kb(int(buyer)))
        except: pass
        edit(cid, mid, f"BALANS POPOLNEN\n\nKlient: {info.get('name')} ({info.get('username')})\nSumma: {amt:,} sum\nTeper balans: {newbal:,} sum", None); return
    if data.startswith("reject_topup_"):
        buyer=data[13:]; pend=load_json("pending_topups.json", {}); info=pend.pop(buyer, {}); save_json("pending_topups.json", pend)
        # esli platil s balansa - vozvrashchaem dengi
        for _o in load_json("orders.json", []):
            if str(_o.get("user_id"))==str(buyer) and _o.get("payment")=="Balans" and _o.get("item")==info.get("item") and _o.get("status")!="Vozvrat na balans":
                add_balance(int(buyer), info.get("price",0)); _o["status"]="Vozvrat na balans"; save_json("orders.json", load_json("orders.json", [])); break
        try: send(int(buyer), "ZAKAZ OTMENYON\nAdmin - Starssum\n\nPrichina: oplata popolneniya ne naydena.\nEsli ty uzhe oplatil, prishli foto cheka eshchyo raz ili napishi v podderzhku.", main_kb(int(buyer)))
        except: pass
        edit(cid, mid, f"POPOLNENIE OTKLONENO\n\nKlient: {info.get('name')}\nSumma: {info.get('amount',0):,} sum\nPrichina: oplata ne naydena.", None); return
    if data == "promo":
        st["state"] = "waiting_promo"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "🎁 Введи промокод:", cancel_kb(uid)); return
    if data == "support":
        st["state"] = "waiting_support"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "💬 Напиши свой вопрос:", cancel_kb(uid)); return
    if data == "ref":
        cnt = load_json("ref_count.json", {}).get(str(uid), 0)
        edit(cid, mid, f"Referalka\n\nTvoya ssylka: https://t.me/StarSumBot?start=ref_{uid}\n\nOtprov eyo druzyam.\nKogda 5 druzey kupyat po 50 zvyozd kazhdyy - ty poluchish 50 zvyozd v podarok.\n\nReferalka rabotaet tolko 1 krug.\n\nU tebya seychas: {cnt}/5 druzey", back_kb(uid)); return
    if data == "history":
        o = [x for x in load_json("orders.json", []) if str(x.get("user_id")) == str(uid)]
        txt = "Istoriya zakazov:\n\n" + ("\n".join([f"{x.get('item')} - {x.get('price',0):,} sum - {x.get('status')}" for x in o[-10:]]) if o else "Poka net zakazov.")
        edit(cid, mid, txt, back_kb(uid)); return
    if data == "reviews":
        rev = load_json("reviews.json", [])
        txt = "Otzyvy klientov\n\n"
        for r in rev[-10:]: txt += f"{'*'*int(r.get('stars',5))}\n{r.get('name')} ({r.get('username')})\n{r.get('text')}\n\n"
        txt += "Hochesh tak zhe? Kupi zvyozdy, NFT ili Premium i ostav svoy otzyv!"
        edit(cid, mid, txt, kb([[btn("✍️ Написать свой отзыв", "leave_review")], [btn("⬅️ Назад", "back")]])); return
    if data == "leave_review":
        st["state"] = "waiting_review"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "✍️ Напиши свой отзыв:", cancel_kb(uid)); return
    if data == "pay_Balance":
        price=d.get("price",0); bal=get_balance(uid)
        if bal<price:
            answer_cb(cb, f"Na balanse ne hvataet. Balans: {bal:,} sum, nuzhno: {price:,} sum", True); return
        # snimaem s balansa
        b=load_json("balances.json", {}); b[str(uid)]=bal-price; save_json("balances.json", b)
        d["payment_method"]="Balans"; d["price"]=price; save_order(uid, d.get("username") or f"@{user.get('username','')}", user.get("first_name",""), d.get("item",""), price, "Balans")
        pend=load_json("pending_receipts.json", {}); pend[str(uid)]={"item": d.get("item",""), "name": user.get("first_name",""), "username": d.get("username") or f"@{user.get('username','')}", "price": price}; save_json("pending_receipts.json", pend)
        clear_state(uid)
        # klientu - kak pri obychnoy pokupke
        send(cid, f"✅ Oplata s balansa proshla!\n\nZakaz: {d.get('item')}\nSumma: {price:,} sum\nSpisano s balansa. Ostalos: {bal-price:,} sum\n\nStatus: ozhidanie.\nAdmin seychas proveryaet i otpravit tebe zakaz. Podozhdi 1 minutu.")
        # adminu - chelovek oplatil, zhdyot popolnenie
        to_admin(f"OPLATA S BALANSA - ZHDET POPOLNENIYA\n\nKlient: {user.get('first_name','')} ({d.get('username') or '@'+user.get('username','')})\nID: {uid}\nZakaz: {d.get('item')}\nSumma: {price:,} sum\nOplata: s balansa (spisano, ostalos {bal-price:,} sum)\n\nOtprav emu zakaz i nazhmi knopku.")
        send(ADMIN_ID, f"Podtverdi zakaz ot {uid}:\n{d.get('item')} - {price:,} sum (s balansa)", kb([[btn("✅ Подтвердить заказ", f"confirm_{uid}")], [btn("❌ Отклонить заказ", f"reject_{uid}")]]))
        return
    if data.startswith("pay_"):
        method = data[4:]; d["payment_method"] = method
        # unikalnaya summa +1 +2 +3
        used = used_unique(); base = d.get("price", 0); add = 1
        while (base + add) in used: add += 1
        d["unique_amount"] = base + add; d["price"] = base + add; d["expires"] = time.time() + 180; st["state"] = "waiting_receipt"; st["data"] = d; save_state(uid, st)
        edit(cid, mid, f"Oplati tochno etu summu: {base+add:,} sum\n\nKarta: {CARD_NUMBER}\nSposob: {method}\nKomu: {d.get('username')}\nZakaz: {d.get('item')}\n\nU tebya 3 minuty, chtoby oplatit i prislat FOTO cheka syuda.\n\nEsli prishlyosh ne foto cheka, a tekst / stiker - poluchish preduprezhdenie.", cancel_kb(uid)); return
    if data.startswith("confirm_"):
        buyer = data[8:]; pend = load_json("pending_receipts.json", {}); info = pend.pop(buyer, {}); save_json("pending_receipts.json", pend)
        o = load_json("orders.json", [])
        for x in reversed(o):
            if str(x.get("user_id")) == str(buyer) and x.get("item") == info.get("item"): x["status"] = "Podtverzhdyon"; break
        save_json("orders.json", o)
        try: send(int(buyer), "Vash zakaz prinyat!\n\nStatus: podtverzhdyon.\nPodozhdi 1 minutu, seychas my otpravim tebe tvoy zakaz.", main_kb(int(buyer)))
        except: pass
        try:
            _r=load_json('referrals.json', {})
            for _rid,_inv in _r.items():
                _lst=_inv.get('invited',[]) if isinstance(_inv, dict) else _inv
                if str(buyer) in [str(x) for x in _lst]:
                    if check_referral_tier1(int(_rid)): send(int(_rid), 'REFERALKA 1')
                    if check_referral_reward(int(_rid)): send(int(_rid), 'REFERALKA 2')
        except: pass
        edit(cid, mid, f"ZAKAZ PODTVERZHDYON\n\nKlient: {info.get('name')} ({info.get('username')})\nZakaz: {info.get('item')}\nSumma: {info.get('price',0):,} sum", None); return
    if data.startswith("reject_"):
        buyer = data[7:]; pend = load_json("pending_receipts.json", {}); info = pend.pop(buyer, {}); save_json("pending_receipts.json", pend)
        o = load_json("orders.json", [])
        for x in reversed(o):
            if str(x.get("user_id")) == str(buyer) and x.get("item") == info.get("item"): x["status"] = "Otklonyon - oplata ne naydena"; break
        save_json("orders.json", o)
        # esli platil s balansa - vozvrashchaem dengi
        for _o in load_json("orders.json", []):
            if str(_o.get("user_id"))==str(buyer) and _o.get("payment")=="Balans" and _o.get("item")==info.get("item") and _o.get("status")!="Vozvrat na balans":
                add_balance(int(buyer), info.get("price",0)); _o["status"]="Vozvrat na balans"; save_json("orders.json", load_json("orders.json", [])); break
        try: send(int(buyer), "ZAKAZ OTMENYON\nAdmin - Starssum\n\nPrichina: oplata ne naydena.\n\nMy proverili oplatu, no ne nashli eyo. Esli ty uzhe oplatil, prishli syuda foto cheka eshchyo raz ili napishi v podderzhku.", main_kb(int(buyer)))
        except: pass
        edit(cid, mid, f"ZAKAZ OTKLONYON\n\nKlient: {info.get('name')}\nZakaz: {info.get('item')}\nPrichina: oplata ne naydena.", None); return
    if data.startswith("pub_review_"):
        buyer = data[11:]; pend = load_json("pending_reviews.json", []); item = None
        for x in pend:
            if str(x.get("user_id")) == buyer: item = x; break
        if item: pend.remove(item); save_json("pending_reviews.json", pend); rev = load_json("reviews.json", []); rev.append(item); save_json("reviews.json", rev)
        edit(cid, mid, "Otzyv opublikovan.", None); return
    if data.startswith("rej_review_"):
        buyer = data[11:]; pend = load_json("pending_reviews.json", []); pend = [x for x in pend if str(x.get("user_id")) != buyer]; save_json("pending_reviews.json", pend); edit(cid, mid, "Otzyv otklonyon.", None); return
    if data == "cancel":
        was = ""
        if d.get("stars"): was = f"Bylo: {d.get('stars')} zvyozd"
        elif d.get("nft_name"): was = f"Bylo: {d.get('nft_name')}"
        elif d.get("premium_months"): was = f"Bylo: Premium {d.get('premium_months')} mes."
        elif d.get("item"): was = f"Bylo: {d.get('item')}"
        to_admin(f"ZAKAZ OTMENYON\nAdmin - Starssum\nKlient: {user.get('first_name','')} (@{user.get('username','')})\n{was}")
        clear_state(uid); edit(cid, mid, f"ZAKAZ OTMENYON\nAdmin - Starssum\n{was}", main_kb(uid)); return
def main():
    if not BOT_TOKEN or "VSTAV" in BOT_TOKEN:
        print("VSTAV TOKEN V 3-YU STROCHKU: BOT_TOKEN = ..."); return
    print("Bot zapushchen! Rabotaet v Pydroid.")
    offset = 0
    while True:
        try:
            r = api("getUpdates", {"offset": offset, "timeout": 30})
            for u in r.get("result", []) if r.get("ok") else []:
                offset = u["update_id"] + 1
                if "message" in u: handle_message(u["message"])
                elif "callback_query" in u: handle_callback(u["callback_query"])
            check_expired()
        except Exception as e:
            print("Oshibka:", e); time.sleep(5)
if __name__ == "__main__": main()
