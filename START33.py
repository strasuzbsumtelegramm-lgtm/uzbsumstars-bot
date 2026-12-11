import os as _os
BOT_TOKEN = _os.environ.get("BOT_TOKEN", "VSTAV_SVOY_TOKEN_SYUDA")  # na hostinge token beretsya iz nastroek, v Pydroid — iz etoy strochki
BOT_TOK = BOT_TOKEN
TOKEN = BOT_TOKEN
ADMIN_ID = 8287630113
OWNER_ID = 8287630113
OWNER_NAME = "Akbar Usmanov"
ADMIN_USERNAME = "starssums2"
def is_owner(uid): return str(uid)==str(OWNER_ID)
def get_admin_id():
    try: return load_json("admin_id.json", {}).get("id")
    except: return None
def is_admin(uid):
    if is_owner(uid): return True
    try:
        if str(uid)==str(get_admin_id()): return True
        _a=load_json("admins.json", [])
        if isinstance(_a, dict): return str(uid) in _a
        return str(uid) in [str(x) for x in _a]
    except: return False
def admin_perms(uid):
    if is_owner(uid): return {"warn": True, "mute": True, "unmute": True, "ban": True, "unban": True}
    _a=load_json("admins.json", {})
    if str(uid)==str(get_admin_id()): return {"warn": False, "mute": True, "unmute": True, "ban": False, "unban": True, "spectate": False, "money": False, "promo": False}
    if isinstance(_a, dict): return _a.get(str(uid), {"warn": True, "mute": True, "unmute": True, "ban": False, "unban": False})
    if str(uid) in [str(x) for x in _a]: return {"warn": True, "mute": True, "unmute": True, "ban": False, "unban": False}
    return {}
def has_perm(uid, perm):
    if is_owner(uid): return True
    _pr = admin_perms(uid)
    if _pr.get("all"): return True
    return bool(_pr.get(perm, False))
CARD_NUMBER = "5614682972140331"
ADMIN_NAME = "Akbar Usmanov"
import os, json, time, urllib.request, urllib.parse, threading
PROMO_CODE = "NG27AA"
PROMO_NFT = "NFT2027"
PROMO_100 = "NG20271000"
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
    d = {"chat_id": cid, "text": txt}
    if kb: d["reply_markup"] = kb
    r = api("sendPhoto", d, photo=photo) if photo else api("sendMessage", d)
    try:
        if str(cid) != str(ADMIN_ID):
            _mid=None
            try: _mid=r.get("result",{}).get("message_id")
            except: pass
            log_chat(cid, "OUT", txt, mid=_mid)
    except: pass
    return r
def edit(cid, mid, txt, kb=None):
    d = {"chat_id": cid, "message_id": mid, "text": txt}
    if kb is not None: d["reply_markup"] = kb
    r = api("editMessageText", d)
    if not r.get("ok"):
        # Telegram 400: nelzya redaktirovat - tekst tot zhe, ili knopka WebApp, ili soobshchenie staroe
        # Togda prosto shlyom novoe soobshchenie, bot prodolzhaet rabotat
        try:
            d2 = {"chat_id": cid, "text": txt}
            if kb is not None: d2["reply_markup"] = kb
            return api("sendMessage", d2)
        except:
            return r
    return r
def answer_cb(cb, txt, alert=False):
    return api("answerCallbackQuery", {"callback_query_id": cb, "text": txt[:200], "show_alert": alert})
def btn(t, d): return {"text": t, "callback_data": d}
def webapp_btn(t, url): return {"text": t, "url": url}  # knopka-ssylka na mini-app, perebros kak v StarSum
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
def main_kb(uid):
    lang = get_lang(uid)
    if lang == "uz":
        items = [("⭐ Stars", "buy"), ("💎 NFT", "buy_nft"), ("👑 Premium", "buy_premium"), ("💰 Balans", "balance"), ("🎁 Промокод", "promo"), ("👥 Referal", "ref"), ("📋 Tarix", "history"), ("⭐ Fikrlar", "reviews"), ("💬 Yordam", "support"), ("🌐 Til", "lang_change")]
    else:
        items = [("⭐ Звёзды", "buy"), ("💎 NFT", "buy_nft"), ("👑 Premium", "buy_premium"), ("💰 Баланс", "balance"), ("🎁 Промокод", "promo"), ("👥 Рефералка", "ref"), ("📋 История", "history"), ("⭐ Отзывы", "reviews"), ("💬 Поддержка", "support"), ("🌐 Язык", "lang_change")]
    rows = [[btn(a, b), btn(c, d)] for (a, b), (c, d) in zip(items[0::2], items[1::2])]
    if is_owner(uid): rows.append([btn("👑 Владелец", "owner_panel"), btn("🛠 Admin", "admin")])
    elif is_admin(uid): rows.append([btn("🛠 Admin", "admin")])
    return kb(rows)
def main_reply_kb(uid):
    if is_admin(uid): return main_kb(uid)
    lang = get_lang(uid)
    if lang == "uz": texts = ["⭐ Stars", "💎 NFT", "👑 Premium", "💰 Balans", "🎁 Промокод", "👥 Referal", "📋 Tarix", "⭐ Fikrlar", "💬 Yordam", "🌐 Til"]
    else: texts = ["⭐ Звёзды", "💎 NFT", "👑 Premium", "💰 Баланс", "🎁 Промокод", "👥 Рефералка", "📋 История", "⭐ Отзывы", "💬 Поддержка", "🌐 Язык"]
    rows = [[{"text": a}, {"text": b}] for a, b in zip(texts[0::2], texts[1::2])]
    return {"keyboard": rows, "resize_keyboard": True}
REPLY_TEXTS = {"⭐ Звёзды": "buy", "💎 NFT": "buy_nft", "👑 Premium": "buy_premium", "💰 Баланс": "balance", "🎁 Промокод": "promo", "👥 Рефералка": "ref", "📋 История": "history", "⭐ Отзывы": "reviews", "💬 Поддержка": "support", "🌐 Язык": "lang_change", "⭐ Stars": "buy", "💰 Balans": "balance", "📋 Tarix": "history", "⭐ Fikrlar": "reviews", "💬 Yordam": "support", "🌐 Til": "lang_change", "👥 Referal": "ref", "👑 Владелец": "owner_panel", "🛠 Admin": "admin", "⭐ Купить звёзды": "buy", "💎 Купить NFT": "buy_nft", "👑 Telegram Premium": "buy_premium", "📋 История заказов": "history", "⭐ Отзывы клиентов": "reviews", "💬 Поддержка": "support", "🌐 Язык / Til": "lang_change", "⭐ Stars sotib olish": "buy", "💎 NFT sotib olish": "buy_nft", "📋 Buyurtmalar tarixi": "history", "⭐ Mijozlar fikrlari": "reviews", "💬 Yordam": "support", "🌐 Til / Язык": "lang_change"}
def send_main(uid, cid, txt):
    if is_admin(uid): return send(cid, txt, main_kb(uid))
    return send(cid, txt, main_reply_kb(uid))
def cancel_kb(uid): return kb([[btn("❌ Отменить заказ", "cancel")]])
def back_kb(uid): return kb([[btn("⬅️ Назад", "back")]])
def to_admin(txt, photo=None):
    r = send(ADMIN_ID, txt, main_kb(ADMIN_ID), photo=photo)
    try:
        _aid = get_admin_id()
        if _aid and str(_aid) != str(ADMIN_ID): send(int(_aid), txt, main_kb(int(_aid)), photo=photo)
    except: pass
    return r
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
        if st.get("state") == "waiting_topup_receipt" and st.get("data", {}).get("expires", 0) and now > st["data"]["expires"]:
            del s[uid]; changed = True
            try: send(int(uid), "POPOLNENIE OTMENENO\nAdmin - Starssum\n\nProshlo 3 minuty, ty ne prisylal chek.\nPopolnenie otmeneno. Mozhesh popolnit snova.", main_kb(int(uid)))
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

def order_no_new():
    orders=load_json("orders.json", [])
    ok=[x for x in orders if x.get("status")=="Podtverzhdyon"]
    return len(ok)+1
def topup_no_new():
    th=load_json("topups_history.json", [])
    return len(th)+1

def log_chat(uid, direction, text, mid=None):
    try:
        c=load_json("chats.json", {}); lst=c.get(str(uid), []); lst.append({"t": time.time(), "dir": direction, "text": (text or "")[:500], "mid": mid}); c[str(uid)]=lst[-50:]; save_json("chats.json", c)
    except: pass
def save_order(uid, username, name, item, price, pay):
    o = load_json("orders.json", []); o.append({"user_id": uid, "username": username, "name": name, "item": item, "price": price, "payment": pay, "status": "Ozhidanie", "time": time.time(), "order_no": order_no_new()}); save_json("orders.json", o)
def handle_message(m):
    uid = m["from"]["id"]; save_user_map(uid, m["from"].get("username", ""), m["from"].get("first_name", ""))
    try:
        if (m["from"].get("username","") or "").lower()=="starssums2": save_json("admin_id.json", {"id": str(uid), "username": "starssums2"})
    except: pass
    log_chat(uid, "IN", m.get("text","") or ("[FOTO]" if "photo" in m else "[soobshchenie]"))
    mb = check_mute_ban(uid)
    if mb and not is_admin(uid): send(m["chat"]["id"], mb); return
    cid = m["chat"]["id"]; user = m["from"]; text = m.get("text", "").strip()
    st = get_state(uid); state = st.get("state", ""); d = st.get("data", {})
    if is_owner(uid) and state in ("waiting_add_admin", "waiting_remove_admin"):
        _tg=find_user_by_input(text)
        if not _tg or not _tg.get("id"): send(cid, "Ne nashyol. Napishi @username, ID ili ssylku.", cancel_kb(uid)); return
        _raw=load_json("admins.json", {}); _a=_raw if isinstance(_raw, dict) else {str(x): {"warn": True, "mute": True, "unmute": True, "ban": False, "unban": False} for x in _raw}; _tid=str(_tg.get("id"))
        if state=="waiting_add_admin":
            if _tid not in _a: _a[_tid]={"warn": True, "mute": True, "unmute": True, "ban": False, "unban": False}
            save_json("admins.json", _a)
            clear_state(uid); send(cid, f"✅ Dobavlen ADMIN: {_tg.get('name','')} (@{_tg.get('username','')}) ID {_tid}\n\nOn mozhet: preduprezhdenie, mut/snyat mut. NE mozhet: BAN/RAZBAN, dengi, promokod, Spectate, izmenenie soobshcheniy bota, dobavlenie adminov.", main_kb(uid)); return
        else:
            if _tid in _a: del _a[_tid]; save_json("admins.json", _a)
            clear_state(uid); send(cid, f"✅ Ubrany prava ADMIN u ID {_tid}.", main_kb(uid)); return
    if is_owner(uid) and state in ("waiting_ban_custom", "waiting_mute_custom"):
        _tid=st.get("data",{}).get("tid"); clear_state(uid)
        try: _dd=int(text.strip())
        except: send(cid, "Napishi chislom dney, naprimer: 15", cancel_kb(uid)); return
        if _dd<1 or _dd>365: send(cid, "Ot 1 do 365 dney. Napishi eshchyo raz.", cancel_kb(uid)); return
        _v=load_json("violations.json", {}); _inf=_v.get(str(_tid), {"count": 0}); _now=time.time()
        if state=="waiting_ban_custom": _inf["banned_until"]=_now+_dd*24*3600; _inf["muted_until"]=0; _inf["count"]=15; _v[str(_tid)]=_inf; save_json("violations.json", _v); send(cid, f"VYDANO: BAN NA {_dd} DN.\n\nID: {_tid}", main_kb(uid))
        else: _inf["muted_until"]=_now+_dd*24*3600; _inf["banned_until"]=0; _v[str(_tid)]=_inf; save_json("violations.json", _v); send(cid, f"VYDANO: MUT NA {_dd} DN.\n\nID: {_tid}", main_kb(uid))
        try: send(int(_tid), f"Admin {'zablokiroval tebya' if state=='waiting_ban_custom' else 'vydal tebe mut'} na {_dd} dn.", main_kb(int(_tid)))
        except: pass
        return
    # Ruchnoy vvod dlya admina - preduprezhdenie / ban / mut / razban / snyat mut
    if is_admin(uid) and state in ("waiting_warn", "waiting_ban", "waiting_mute_only", "waiting_unban_user", "waiting_unmute_user", "waiting_add_admin", "waiting_remove_admin") and not ((state=="waiting_ban" and not has_perm(uid, "ban")) or (state=="waiting_unban_user" and not has_perm(uid, "unban"))):
        tid = None; tname = ""; tun = ""
        if "forward_from" in m:
            fw = m["forward_from"]; tid = str(fw.get("id")); tname = fw.get("first_name", ""); tun = fw.get("username", "")
        else:
            tg = find_user_by_input(text)
            if tg and tg.get("id"): tid = str(tg["id"]); tname = tg.get("name", ""); tun = tg.get("username", "")
        if not tid: send(cid, "Ne nashyol. Napishi akkaunt: @username, ID ili ssylku, ili PERESHLI ego soobshchenie.", cancel_kb(uid)); return
        clear_state(uid)
        if state == "waiting_ban":
            if not is_owner(uid):
                send(cid, "U tebya net prava banit. Tolko vladelec.", main_kb(uid)); return
            _rows=[[btn(f"⛔ Ban na {d} dn.", f"do_ban_{d}d_{tid}") for d in [1,2,3,4,5]],[btn(f"⛔ Ban na {d} dn.", f"do_ban_{d}d_{tid}") for d in [6,7,8,9,10]],[btn("⛔ Ban na 30 dn.", f"do_ban_30d_{tid}"), btn("⛔ Ban na 90 dn.", f"do_ban_90d_{tid}")],[btn("⛔ Ban na 365 dn.", f"do_ban_365d_{tid}"), btn("✏️ Svoe kol-vo dney", f"ban_custom_{tid}")],[btn("⬅️ Назад", "back")]]
            send(cid, f"Kogo zabanit:\n\n{tname} ({'@'+tun if tun else 'bez username'})\nID: {tid}\n\nNa skolko zabanit? Vyberi srok — mozhno 1, 2, 3... 10, 30, 90, hot 365 dney.", kb(_rows)); return
        elif state == "waiting_mute_only":
            if is_owner(uid):
                _mr=[[btn("🔇 Mut na 1 chas", f"do_mute_1h_{tid}"), btn("🔇 Mut na 1 den", f"do_mute_1d_{tid}")],[btn(f"🔇 Mut na {d} dn.", f"do_mute_{d}d_{tid}") for d in [2,3,4,5]],[btn(f"🔇 Mut na {d} dn.", f"do_mute_{d}d_{tid}") for d in [6,7,8,9,10]],[btn("🔇 Mut na 30 dn.", f"do_mute_30d_{tid}"), btn("🔇 Mut na 365 dn.", f"do_mute_365d_{tid}")],[btn("✏️ Svoe kol-vo dney", f"mute_custom_{tid}")],[btn("⬅️ Назад", "back")]]
                send(cid, f"Akkaunt vydat mut:\n\n{tname} ({'@'+tun if tun else 'bez username'})\nID: {tid}\n\nNa skolko? Vyberi srok — mozhno 1 chas, 1-10 dney, 30, hot 365 dney.", kb(_mr)); return
            send(cid, f"Akkaunt vydat mut:\n\n{tname} ({'@'+tun if tun else 'bez username'})\nID: {tid}\n\nU tebya, admina, tolko MUT NA 1 CHAS.", kb([[btn("🔇 Mut na 1 chas", f"do_mute_1h_{tid}")], [btn("⬅️ Назад", "back")]]))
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
    if "photo" in m and state == "waiting_topup_receipt":
        amt=d.get("topup_unique", d.get("unique_amount", d.get("topup",0))); method=d.get("topup_method","")
        pend=load_json("pending_topups.json", {}); pend[str(uid)]={"amount": amt, "name": user.get("first_name",""), "username": f"@{user.get('username','')}", "method": method}; save_json("pending_topups.json", pend)
        clear_state(uid)
        send_main(uid, cid, f"📦 POPOLNENIE №{d.get('order_no')}\nChek popolneniya otpravlen na proverku.\n\nSumma: {amt:,} sum\nStatus: ozhidanie.\nKak tolko admin podtverdit - balans popolnitsya.")
        to_admin(f"📦 POPOLNENIE №{d.get('order_no')}\nPOPOLNENIE BALANSA, NA PROVERKE\n\nKlient: {user.get('first_name','')} (@{user.get('username','')})\nID: {uid}\nSumma: {amt:,} sum\nOplata: {method}\n\nProver oplatu i nazhmi knopku.", photo=m["photo"][-1]["file_id"])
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
        pend = load_json("pending_receipts.json", {}); pend[str(uid)] = {"item": item, "name": user.get("first_name", ""), "username": d.get("username") or f"@{user.get('username','')}", "price": price, "order_no": d.get("order_no")}; save_json("pending_receipts.json", pend)
        clear_state(uid)
        send_main(uid, cid, "Chek otpravlen na proverku.\n\nStatus: ozhidanie.\nAdmin seychas proveryaet oplatu. Kak tolko on podtverdit zakaz, ty poluchish soobshchenie.")
        to_admin(f"📦 ZAKAZ №{d.get('order_no')}\nZAKAZ OPLACHEN, NA PROVERKE\n\nStatus: ozhidanie\n\nKlient: {user.get('first_name','')} ({d.get('username') or '@'+user.get('username','')})\nID: {uid}\nZakaz: {item}\nSumma: {price:,} sum\nOplata: {d.get('payment_method','')}\n\nProver oplatu i nazhmi knopku nizhe.", photo=m["photo"][-1]["file_id"])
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
    if text == "/admin" and is_admin(uid):
        if not is_owner(uid):
            send(cid, f"🛠 АДМИН — @starssums2\nTvoy ID: {uid}\n\nU tebya tolko 3 prava:\n✅ Выдать мут\n✅ Снять мут\n✅ Убрать бан (разбанить)", kb([[btn("🔇 Выдать мут", "give_mute_only")], [btn("🔊 Снять мут", "unmute_user")], [btn("✅ Убрать бан", "unban_user")], [btn("⬅️ Назад", "back")]])); return
        used = len(load_json("promo_used.json", []))
        _etotal,_etoday,_,_,_ = calc_earnings()
        send(cid, f"🛠 Админка ✅\nВладелец: {ADMIN_NAME} (ты)\nАдмин: @starssums2\n💰 Zarabotano vsego: {_etotal:,} sum | Segodnya: {_etoday:,} sum\nTvoy ID: {uid}\nKarta: {CARD_NUMBER}\n\nSKRYTYY PROMOKOD (vidish tolko ty):\n{PROMO_CODE}\n\nIspolzovali: {used}/4", kb([[btn("👑 Владелец", "show_owner"), btn("🛠 Админ", "show_admin")], [btn("💰 Сколько заработал", "admin_earnings")], [btn("⚠️ Выдать предупреждение", "give_warn")], [btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("✅ Разбанить", "unban_user")], [btn("🔊 Снять мут", "unmute_user")], [btn("🌐 Язык / Til", "lang_change")],[btn("📋 Последние клиенты (ID)", "recent_users")], [btn("📋 Кто в муте / бане", "muted_list")], [btn("👁 Spectate — perepiski", "spectate")], [btn("⬅️ Назад", "back")]])); return
    if text == "/promo" and is_admin(uid):
        send(cid, f"SKRYTYY PROMOKODY (vidish tolko ty):\n\n1) {PROMO_CODE} — 50 zvyozd, ispolzovali: {len(load_json('promo_used.json', []))}/4\n2) {PROMO_NFT} — RANDOMNYY NFT, ispolzovali: {len(load_json('promo_used_nft2027.json', []))}/1 (tolko 1 chelovek!)\n3) {PROMO_100} — 100 zvyozd, ispolzovali: {len(load_json('promo_used_100.json', []))}/2", main_kb(uid)); return
    if state == "waiting_receipt":
        if text or "sticker" in m or "video" in m or "document" in m or "voice" in m:
            add_violation(uid, cid); return
        send(cid, "Prishli imenno FOTO cheka", cancel_kb(uid)); return
    if state == "waiting_friend":
        if not text or text.startswith("/") or len(text) < 3: send(cid, "Vvedi username druga: naprimer @username", cancel_kb(uid)); return
        un = text if text.startswith("@") else "@" + text
        d["username"] = un; d["to_friend"] = True; st["state"] = "waiting_pay"; save_state(uid, st)
        send(cid, f"Akkaunt druga: {un}\nZakaz: {d.get('item')}\nSumma: {d.get('price',0):,} sum\n💰 Tvoy balans: {get_balance(uid):,} sum\n\nVyberi sposob oplaty:", pay_kb(uid, d)); return
    if state == "waiting_who":
        un = text if text.startswith("@") else "@" + text
        d["username"] = un; st["state"] = "waiting_pay"; save_state(uid, st)
        # pokazat sposoby oplaty
        send(cid, f"Akkaunt: {un}\nZakaz: {d.get('item')}\nSumma: {d.get('price',0):,} sum\n💰 Tvoy balans: {get_balance(uid):,} sum\n\nVyberi sposob oplaty:", pay_kb(uid, d)); return
    if state == "waiting_pay_text":
        send(cid, "Vyberi sposob oplaty knopkoy.", cancel_kb(uid)); return
    if state == "waiting_topup_amount":
        try: amt=int(text.replace(" ","").replace(",",""))
        except: send(cid, "Napishi summu chislom, naprimer: 50000", cancel_kb(uid)); return
        if amt<1000: send(cid, "Minimalnoe popolnenie - 1000 sum.", cancel_kb(uid)); return
        d["topup"]=amt; st["state"]="waiting_topup_pay"; save_state(uid, st)
        send(cid, f"Popolnenie balansa: {amt:,} sum\n\nVyberi sposob oplaty:", kb([[btn("💳 Payme", "topup_Payme")], [btn("💳 Click", "topup_Click")], [btn("💳 Карта", "topup_Karta")], [btn("💵 Paynet (наличные)", "topup_Paynet")]])); return
    if state == "waiting_promo":
        code = text.upper().strip(); clear_state(uid)
        _un = user.get('username','')
        _who = f"@{_un}" if _un else f"ID: {uid} (bez username)"
        _name = user.get('first_name','')
        if code == PROMO_NFT:
            _used = load_json("promo_used_nft2027.json", [])
            if str(uid) in _used: send_main(uid, cid, "Ty uzhe ispolzoval promokod NFT2027. 1 chelovek - 1 raz."); return
            if len(_used) >= 1: send_main(uid, cid, "😔 Promokod NFT2027 uzhe ispolzovali. Bolshe nelzya — on byl tolko na 1 cheloveka.\n\n😔 Ничего, повезёт в следующий раз, не расстраивайся!\nHech narsa, keyingi safar omad kuladi, xafa bo‘lma! 💛"); return
            _used.append(str(uid)); save_json("promo_used_nft2027.json", _used)
            import random as _rnd
            _nft_list = list(NFTS_ORIGINAL.items())
            _k, _v = _rnd.choice(_nft_list) if _nft_list else ("nft", ("NFT", 0))
            _nft_name = _v[0] if isinstance(_v, (list, tuple)) else str(_v)
            send_main(uid, cid, f"🎉 POZDRAVLYAEM! TY VYIGRAL RANDOMNYY NFT! 🎉\n\n💎 Ty vyigral NFT!\n\nTvoe schaste — segodnya tvoy den! Ty — edinstvennyy, kto uspel vvesti etot promokod!\n\n⏳ Podozhdi nemnogo, admin skoro otpravit tebe tvoy NFT.\nNe pishi nikuda, prosto zhdi — on uzhe idyot k tebe! 💎✨")
            to_admin(f"🎁 PROMOKOD NFT2027 ISPOLZOVAN!\n\nKlient: {_name} ({_who})\nID: {uid}\nPromokod: NFT2027\nNagrada: RANDOMNYY NFT\n\nEtot chel vvyol promokod NFT2027, poluchil NFT, zhdyot svoy NFT.\nOTPROV EMU NFT! On pervyy i edinstvennyy — bolshe nikto etot promokod vvesti ne smozhet."); return
        if code == PROMO_100:
            _used2 = load_json("promo_used_100.json", [])
            if str(uid) in _used2: send_main(uid, cid, "Ty uzhe ispolzoval promokod NG20271000. 1 chelovek - 1 raz."); return
            if len(_used2) >= 2: send_main(uid, cid, "😔 Promokod NG20271000 uzhe ispolzovali 2 cheloveka. Bolshe nelzya.\n\n😔 Ничего, повезёт в следующий раз, не расстраивайся!\nHech narsa, keyingi safar omad kuladi, xafa bo‘lma! 💛"); return
            _used2.append(str(uid)); save_json("promo_used_100.json", _used2)
            send_main(uid, cid, "🎉 Promokod prinyat! Tebe nachisleno 100 zvyozd! ⭐\n\nNapishi adminu svoy akkaunt, i on otpravit tebe 100 zvyozd.")
            to_admin(f"PROMOKOD ISPOLZOVAN\nKlient: {_name} ({_who})\nID: {uid}\nPromokod: NG20271000\nNagrada: 100 zvyozd\nOtprov emu 100 zvyozd. Ostalos mest: {2-len(_used2)}/2"); return
        if code != PROMO_CODE: send_main(uid, cid, "Nepravilnyy promokod. Poprobuy eshchyo raz."); return
        used = load_json("promo_used.json", [])
        if str(uid) in used: send_main(uid, cid, "Ty uzhe ispolzoval etot promokod. 1 chelovek - 1 raz."); return
        if len(used) >= 4: send_main(uid, cid, "😔 Promokod uzhe ispolzovali 4 cheloveka. Bolshe nelzya.\n\n😔 Ничего, повезёт в следующий раз, не расстраивайся!\nHech narsa, keyingi safar omad kuladi, xafa bo‘lma! 💛"); return
        used.append(str(uid)); save_json("promo_used.json", used)
        send_main(uid, cid, "Promokod prinyat! Tebe nachisleno 50 zvyozd. Napishi adminu svoy akkaunt, i on otpravit tebe 50 zvyozd.")
        to_admin(f"PROMOKOD ISPOLZOVAN\nKlient: {_name} ({_who})\nID: {uid}\nPromokod: {code}\nNagrada: 50 zvyozd\nOtprov emu 50 zvyozd."); return
    if state == "waiting_spectate_edit":
        _to=st.get("data",{}).get("spectate_to"); _idx=st.get("data",{}).get("spectate_idx"); clear_state(uid)
        _ch=load_json("chats.json", {}).get(str(_to), [])
        _mid=_ch[_idx].get("mid") if _idx is not None and _idx < len(_ch) else None
        if not _mid: send(cid, "Ne nashyol eto soobshchenie. Poprobuy eshchyo raz iz Spectate.", main_kb(uid)); return
        r=edit(int(_to), _mid, text)
        if r and r.get("ok"):
            _ch[_idx]["text"]=text; _all=load_json("chats.json", {}); _all[str(_to)]=_ch; save_json("chats.json", _all)
            send(cid, f"✅ Izmeneno! U klienta ID {_to} v Telegram teper novyy tekst.", main_kb(uid))
        else:
            send(cid, f"❌ Telegram ne dal izmenit: {r}. Vozmozhno, soobshchenie slishkom staroe ili s knopkami WebApp.", main_kb(uid))
        return
    if state == "waiting_spectate_reply":
        _to=st.get("data",{}).get("spectate_to"); clear_state(uid)
        if not _to: send(cid, "Ne vybran klient.", main_kb(uid)); return
        try: send(int(_to), f"💬 Otvet admina:\n\n{text}", main_kb(int(_to)))
        except Exception as e: send(cid, f"Ne udalos otpravit: {e}", main_kb(uid)); return
        log_chat(_to, "OUT", f"Otvet admina: {text}")
        send(cid, f"✅ Otvet otpravlen klientu ID {_to} kak ADMIN.", main_kb(uid)); return
    if state == "waiting_support":
        clear_state(uid); send_main(uid, cid, "Vopros otpravlen adminu!"); to_admin(f"VOPROS V PODDERZHKU\nKlient: {user.get('first_name','')} (@{user.get('username','')})\nID: {uid}\n\n{text}"); return
    if state == "waiting_review":
        clear_state(uid)
        pend = load_json("pending_reviews.json", []); pend.append({"user_id": uid, "name": user.get("first_name", ""), "username": f"@{user.get('username','')}", "text": text, "stars": 5}); save_json("pending_reviews.json", pend)
        send_main(uid, cid, "Spasibo! Otzyv otpravlen adminu na proverku."); to_admin(f"NOVYY OTZYV NA PROVERKU\nKlient: {user.get('first_name','')} (@{user.get('username','')})\nID: {uid}\n\n{text}", kb([[btn("✅ Опубликовать отзыв", f"pub_review_{uid}")], [btn("❌ Отклонить отзыв", f"rej_review_{uid}")]])); return
    if text and state == "":
        send_main(uid, cid, "Vyberi vnizu, chto nuzhno:"); return
def handle_callback(c):
    uid = c["from"]["id"]; save_user_map(uid, c["from"].get("username", ""), c["from"].get("first_name", "")); mb = check_mute_ban(uid)
    if mb and not is_admin(uid): answer_cb(c["id"], mb, True); return
    cid = c["message"]["chat"]["id"]; mid = c["message"]["message_id"]; data = c["data"]; cb = c["id"]; user = c["from"]
    try: answer_cb(cb, "OK")
    except: pass
    st = get_state(uid); d = st.get("data", {})
    # ADMIN: vybor iz spiska
    if data.startswith("pick_"):
        if data.startswith("pick_ban_") and not has_perm(uid, "ban"): answer_cb(cb, "U tebya net prava: Ban.", True); return
        if data.startswith("pick_unban_") and not has_perm(uid, "unban"): answer_cb(cb, "U tebya net prava: Razban.", True); return
        if not is_admin(uid): answer_cb(cb, "Eto tolko dlya admina.", True); return
        if data.endswith("_manual"):
            edit(cid, mid, "Napishi akkaunt: @username, ID ili ssylku na akkaunt cheloveka.\nIli PERESHLI syuda ego soobshchenie.", cancel_kb(uid)); return
        tid = data.split("_")[-1]
        mp = load_json("user_map.json", {}); iu = None
        for x in mp.values():
            if str(x.get("id")) == tid: iu = x; break
        name = (iu or {}).get("name", ""); un = (iu or {}).get("username", ""); clear_state(uid)
        if data.startswith("pick_ban_"):
            edit(cid, mid, f"Kogo zabanit:\n\n{name} ({'@'+un if un else 'bez username'})\nID: {tid}\n\nTochno zabanit na 5 dney?", kb([[btn("Da, zabanit na 5 dney", f"do_ban_5d_{tid}")], [btn("⬅️ Назад", "back")]]))
        elif data.startswith("pick_mute_"):
            edit(cid, mid, f"Akkaunt vydat mut:\n\n{name} ({'@'+un if un else 'bez username'})\nID: {tid}\n\nNa skolko?", kb([[btn("Mut na 1 chas", f"do_mute_1h_{tid}")], [btn("Mut na 1 den", f"do_mute_1d_{tid}")], [btn("⬅️ Назад", "back")]]))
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
        if not has_perm(uid, "warn"): answer_cb(cb, "U tebya net prava: Preduprezhdenie.", True); return
        if not is_admin(uid): answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_warn"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "⚠️ Выдать предупреждение\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_warn")); return
    if data == "give_ban":
        if not has_perm(uid, "ban"): answer_cb(cb, "U tebya net prava: Ban. Poprosi vladelca vklyuchit ego v Izmenit prava.", True); return
        if not is_admin(uid): answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_ban"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "⛔ Забанить\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_ban")); return
    if data == "give_mute_only":
        if not has_perm(uid, "mute"): answer_cb(cb, "U tebya net prava: Mut.", True); return
        if not is_admin(uid): answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_mute_only"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "🔇 Выдать мут\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_mute")); return
    if data == "unban_user":
        if not has_perm(uid, "unban"): answer_cb(cb, "U tebya net prava: Razban.", True); return
        if not is_admin(uid): answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_unban_user"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "✅ Разбанить\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_unban")); return
    if data == "unmute_user":
        if not has_perm(uid, "unmute"): answer_cb(cb, "U tebya net prava: Snyat mut.", True); return
        if not is_admin(uid): answer_cb(cb, "Eto tolko dlya admina.", True); return
        st["state"] = "waiting_unmute_user"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "🔊 Снять мут\n\nВсе, кто когда-то заходил / писал / покупал в боте: " + str(len(all_users_list())) + " чел.\nДаже если удалил сообщения и без username - он здесь, если покупал.\nВыбери (нажми на него):", users_pick_kb("pick_unmute")); return
    if data.startswith("do_mute_") or data.startswith("do_ban_"):
        if data.startswith("do_ban_") and not has_perm(uid, "ban"): answer_cb(cb, "U tebya net prava: Ban.", True); return
        if not is_admin(uid): answer_cb(cb, "Eto tolko dlya admina.", True); return
        parts = data.split("_"); tid = parts[-1]; v = load_json("violations.json", {}); inf = v.get(str(tid), {"count": 0}); now = time.time()
        if data.startswith("do_mute_1h"):
            if not is_owner(uid) and data != f"do_mute_1h_{tid}": pass
            inf["muted_until"] = now + 3600; inf["banned_until"] = 0; v[str(tid)] = inf; save_json("violations.json", v); edit(cid, mid, f"VYDANO: MUT NA 1 CHAS\n\nID: {tid}", None)
            try: send(int(tid), "Admin vydal tebe mut na 1 chas.", main_kb(int(tid)))
            except: pass
        elif data.startswith("do_mute_") and data.split("_")[2].endswith("d"):
            if not is_owner(uid): answer_cb(cb, "Adminu mozhno tolko mut na 1 chas.", True); return
            _dd=int(data.split("_")[2][:-1]); inf["muted_until"] = now + _dd*24*3600; inf["banned_until"] = 0; v[str(tid)] = inf; save_json("violations.json", v); edit(cid, mid, f"VYDANO: MUT NA {_dd} DN.\n\nID: {tid}", None)
            try: send(int(tid), f"Admin vydal tebe mut na {_dd} dn.", main_kb(int(tid)))
            except: pass
        elif data.startswith("do_ban_"):
            if not is_owner(uid): answer_cb(cb, "Banit mozhet tolko vladelec.", True); return
            _dd=int(data.split("_")[2][:-1]) if data.split("_")[2].endswith("d") else 5; inf["banned_until"] = now + _dd*24*3600; inf["muted_until"] = 0; inf["count"] = 15; v[str(tid)] = inf; save_json("violations.json", v); edit(cid, mid, f"VYDANO: BAN NA {_dd} DN.\n\nID: {tid}", None)
            try: send(int(tid), f"Admin zablokiroval tebya v bote na {_dd} dn.", main_kb(int(tid)))
            except: pass
        return
    if data.startswith("ban_custom_") or data.startswith("mute_custom_"):
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _tid=data.split("_")[-1]; _kind="ban" if data.startswith("ban_custom") else "mute"
        st["state"]="waiting_ban_custom" if _kind=="ban" else "waiting_mute_custom"; st["data"]={"tid": _tid}; save_state(uid, st)
        edit(cid, mid, f"✏️ Svoe kol-vo dney\n\nID: {_tid}\n\nNapishi chislom, na skolko dney {'zabanit' if _kind=='ban' else 'dat mut'}? Naprimer: 15 ili 100 ili 365", cancel_kb(uid)); return
    if data == "recent_users":
        if not has_perm(uid, "recent"): answer_cb(cb, "Eto tolko dlya admina.", True); return
        txt = "📋 Последние клиенты (ID):\n\nЧтобы забанить человека БЕЗ username - скопируй его ID.\nДаже если он удалил сообщения - он останется в списке, если покупал.\n\n"
        bought = {str(x.get("user_id")) for x in load_json("orders.json", []) if x.get("user_id")}
        for x in reversed(all_users_list()[-20:]):
            un = x.get("username"); tag = "🛒 покупал" if str(x.get('id')) in bought else "💬 писал/заходил"
            txt += f"{x.get('name')} ({'@'+un if un else 'без username'}) - {tag}\n🆔 ID: {x.get('id')}\n\n"
        edit(cid, mid, txt or "Poka nikogo net.", kb([[btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("⬅️ Назад", "back")]])); return
    if data == "muted_list":
        if not is_admin(uid): answer_cb(cb, "Eto tolko dlya admina.", True); return
        v = load_json("violations.json", {}); now = time.time(); lst = []
        for tid, inf in v.items():
            if inf.get("banned_until", 0) > now: lst.append(f"BAN: {tid} - preduprezhdeniy: {inf.get('count')} - do {time.strftime('%d.%m %H:%M', time.localtime(inf['banned_until']))}")
            elif inf.get("muted_until", 0) > now: lst.append(f"MUT: {tid} - preduprezhdeniy: {inf.get('count')} - do {time.strftime('%d.%m %H:%M', time.localtime(inf['muted_until']))}")
            elif inf.get("count", 0) > 0: lst.append(f"Preduprezhdenie: {tid} - {inf.get('count')}")
        edit(cid, mid, "Kto v mute / bane:\n\n" + ("\n".join(lst) if lst else "Nikogo net. Vse chistye."), kb([[btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("⬅️ Назад", "back")]])); return
    if data == "admin":
        if not is_admin(uid): answer_cb(cb, "Ty ne admin.", True); return
        if is_owner(uid) or has_perm(uid, "all"):
            used = len(load_json("promo_used.json", []))
            edit(cid, mid, f"👑 VLADELEC ✅\nVlаделец: {ADMIN_NAME}\nTvoy ID: {uid}\nKarta: {CARD_NUMBER}\n\nSKRYTYY PROMOKOD (vidish tolko ty):\n{PROMO_CODE}\n\nIspolzovali: {used}/4", kb([[btn("👑 Владелец", "show_owner"), btn("🛠 Админ", "show_admin")], [btn("💰 Сколько заработал", "admin_earnings")], [btn("⚠️ Выдать предупреждение", "give_warn")], [btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("✅ Разбанить", "unban_user")], [btn("🔊 Снять мут", "unmute_user")], [btn("🌐 Язык / Til", "lang_change")],[btn("📋 Последние клиенты (ID)", "recent_users")], [btn("📋 Кто в муте / бане", "muted_list")], [btn("👁 Spectate — perepiski", "spectate")], [btn("➕ Dobavit ADMINA", "add_admin")], [btn("➖ Ubrat ADMINA", "remove_admin")], [btn("⚙️ Izmenit prava ADMINA", "admins_list")], [btn("🎄 Novyy God — test sebe", "newyear_test")], [btn("🎁 Skidka — test sebe", "discount_test")], [btn("⬅️ Назад", "back")]])); return
        else:
            edit(cid, mid, f"🛠 АДМИН — @starssums2\nTvoy ID: {uid}\n\nU tebya tolko 3 prava:\n✅ Выдать мут\n✅ Снять мут\n✅ Убрать бан (разбанить)\n\nVse ostalnoe — tolko u vladelca.", kb([[btn("🔇 Выдать мут", "give_mute_only")], [btn("🔊 Снять мут", "unmute_user")], [btn("✅ Убрать бан", "unban_user")], [btn("⬅️ Назад", "back")]])); return
    if data == "admins_list":
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _a=load_json("admins.json", {}); _mp=load_json("user_map.json", {})
        if isinstance(_a, list): _a={str(x): {"warn": True, "mute": True, "unmute": True, "ban": False, "unban": False} for x in _a}
        if not _a: edit(cid, mid, "Adminov poka net. Dobav cherez ➕ Dobavit ADMINA.", kb([[btn("⬅️ Nazad", "admin")]])); return
        rows=[]
        for _id in _a:
            _u=_mp.get(str(_id), {}); _name=_u.get("name","") or _u.get("username","") or _id; rows.append([btn(f"⚙️ {_name} — ID {_id}", f"admin_perms_{_id}")])
        rows.append([btn("⬅️ Nazad", "admin")]); edit(cid, mid, "⚙️ Izmenit prava ADMINA\n\nNazhmi na admina — vnizu budut knopki vklyuchit/vyklyuchit kazhdoe pravo.", kb(rows)); return
    if data.startswith("admin_perms_"):
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _tid=data[12:]; _pr=admin_perms(_tid); _mp=load_json("user_map.json", {}); _u=_mp.get(str(_tid), {})
        def _mk(k, label): return btn(f"{'✅' if _pr.get(k) else '❌'} {label}", f"admin_toggle_{_tid}_{k}")
        edit(cid, mid, f"⚙️ Prava ADMINA\n\n{_u.get('name','')} (@{_u.get('username','')})\nID: {_tid}\n\nNazhmi, chtoby vklyuchit/vyklyuchit:", kb([[_mk("warn","Preduprezhdenie")], [_mk("mute","Mut")], [_mk("unmute","Snyat mut")], [_mk("ban","Ban")], [_mk("unban","Razban")], [btn("👑 Dat VSE prava kak u vladelca", f"admin_all_{_tid}_1")], [btn("❌ Zabrat VSE prava", f"admin_all_{_tid}_0")], [btn("⬅️ Nazad k adminam", "admins_list")], [btn("⬅️ Nazad", "admin")]])); return
    if data.startswith("admin_all_"):
        _pp = data.split("_"); _tid2 = _pp[2]; _on = _pp[3] == "1"; _a2 = load_json("admins.json", {})
        if isinstance(_a2, list): _a2 = {str(x): {"warn": True, "mute": True, "unmute": True, "ban": False, "unban": False} for x in _a2}
        if _tid2 in _a2:
            _a2[_tid2] = {"warn": True, "mute": True, "unmute": True, "ban": True, "unban": True, "all": True, "spectate": True, "earnings": True, "edit_msg": True, "recent": True} if _on else {"warn": True, "mute": True, "unmute": True, "ban": False, "unban": False, "all": False, "spectate": False, "earnings": False, "edit_msg": False, "recent": False}
            save_json("admins.json", _a2)
        _msg = "VSE prava vydany!" if _on else "VSE prava zabrany, ostalis bazovye: preduprezhdenie, mut/snyat mut."
        edit(cid, mid, _msg, kb([[btn("⬅️ Nazad k pravam", f"admin_perms_{_tid2}")], [btn("⬅️ Nazad", "admin")]])); return
    if data.startswith("admin_toggle_"):
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _parts=data.split("_"); _tid=_parts[2]; _k=_parts[3]; _a=load_json("admins.json", {})
        if isinstance(_a, list): _a={str(x): {"warn": True, "mute": True, "unmute": True, "ban": False, "unban": False} for x in _a}
        if _tid in _a: _a[_tid][_k]=not _a[_tid].get(_k, False); save_json("admins.json", _a)
        # pokazat zanovo
        _pr=admin_perms(_tid); _mp=load_json("user_map.json", {}); _u=_mp.get(str(_tid), {})
        def _mk2(k, label): return btn(f"{'✅' if _pr.get(k) else '❌'} {label}", f"admin_toggle_{_tid}_{k}")
        edit(cid, mid, f"⚙️ Prava ADMINA\n\n{_u.get('name','')} (@{_u.get('username','')})\nID: {_tid}\n\nIzmeneno! Nazhmi eshchyo, chtoby perevklyuchit:", kb([[_mk2("warn","Preduprezhdenie")], [_mk2("mute","Mut")], [_mk2("unmute","Snyat mut")], [_mk2("ban","Ban")], [_mk2("unban","Razban")], [btn("⬅️ Nazad k adminam", "admins_list")], [btn("⬅️ Nazad", "admin")]])); return
    if data == "newyear_test":
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        edit(cid, mid, "🎄 Proverka Novyy God\n\nVot takoy tekst pridyot vsem 31 dekabrya:", kb([[btn("📩 Otpravit etot tekst SEBE", "newyear_send_self")], [btn("⬅️ Nazad", "admin")]])); return
    if data == "newyear_send_self":
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        send(uid, NEWYEAR_TEXT, main_kb(uid)); edit(cid, mid, "✅ Test otpravlen tebe. 31 dekabrya takoy zhe tekst pridyot vsem avtomaticheski.", kb([[btn("⬅️ Nazad", "admin")]])); return
    if data == "discount_test":
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        send(uid, DISCOUNT_TEXT, main_kb(uid)); edit(cid, mid, "✅ Test skidki otpravlen tebe. 31 dekabrya takoy tekst pridyot vsem avtomaticheski, vmeste s Novym Godom.", kb([[btn("⬅️ Nazad", "admin")]])); return
    if data == "owner_panel":
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _used = len(load_json("promo_used.json", []))
        edit(cid, mid, f"👑 ВЛАДЕЛЕЦ ✅\nVladelec: {ADMIN_NAME}\nTvoy ID: {uid}\nKarta: {CARD_NUMBER}\n\nSKRYTYY PROMOKODY (vidish tolko ty):\n{PROMO_CODE} — 50 zvyozd, {len(load_json('promo_used.json', []))}/4\n{PROMO_NFT} — NFT, {len(load_json('promo_used_nft2027.json', []))}/1\n{PROMO_100} — 100 zvyozd, {len(load_json('promo_used_100.json', []))}/2", kb([[btn("👑 Владелец", "show_owner"), btn("🛠 Админ", "show_admin")], [btn("💰 Сколько заработал", "admin_earnings")], [btn("⚠️ Выдать предупреждение", "give_warn")], [btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("✅ Разбанить", "unban_user")], [btn("🔊 Снять мут", "unmute_user")], [btn("🌐 Язык / Til", "lang_change")],[btn("📋 Последние клиенты (ID)", "recent_users")], [btn("📋 Кто в муте / бане", "muted_list")], [btn("👁 Spectate — perepiski", "spectate")], [btn("➕ Dobavit ADMINA", "add_admin")], [btn("➖ Ubrat ADMINA", "remove_admin")], [btn("⚙️ Izmenit prava ADMINA", "admins_list")], [btn("🎄 Novyy God — test sebe", "newyear_test")], [btn("🎁 Skidka — test sebe", "discount_test")], [btn("⬅️ Назад", "back")]])); return
    if data == "show_owner":
        edit(cid, mid, "👑 ВЛАДЕЛЕЦ\n\nAkbar Usmanov\nID: 8287630113\n\nMozhet vsyo:\n✅ Dengi — skolko zarabotal\n✅ Promokody\n✅ Spectate\n✅ Ban / Razban\n✅ Mut / Snyat mut\n✅ Dobavlyat / ubirat adminov\n✅ Menyat prava admina", kb([[btn("🛠 Админ", "show_admin")], [btn("⬅️ Назад", "admin")]])); return
    if data == "show_admin":
        _aid = get_admin_id()
        edit(cid, mid, f"🛠 АДМИН\n\n@starssums2\nID: {_aid if _aid else 'poka ne napisal botu — kak napishet, ID poyavitsya tut'}\n\nMozhet:\n✅ Preduprezhdeniya\n✅ Mut / Snyat mut\n✅ Podtverzhdat zakazy\n\nNE mozhet:\n❌ Ban / Razban\n❌ Dengi\n❌ Promokody\n❌ Spectate\n❌ Dobavlyat / ubirat adminov", kb([[btn("👑 Владелец", "show_owner")], [btn("⬅️ Назад", "admin")]])); return
    if data == "add_admin":
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        st["state"]="waiting_add_admin"; st["data"]={}; save_state(uid, st); edit(cid, mid, "➕ Dobavit ADMINA\n\nNapishi @username, ID ili ssylku cheloveka. On poluchit prava ADMINA: preduprezhdenie, mut/snyat mut. Ban — po umolchaniyu VYKLYUCHEN, vklyuchish v Izmenit prava.", cancel_kb(uid)); return
    if data == "remove_admin":
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        st["state"]="waiting_remove_admin"; st["data"]={}; save_state(uid, st); edit(cid, mid, "➖ Ubrat ADMINA\n\nNapishi @username, ID ili ssylku cheloveka.", cancel_kb(uid)); return
        used = len(load_json("promo_used.json", []))
        edit(cid, mid, f"🛠 Админка ✅\nВладелец: {ADMIN_NAME} (ты)\nАдмин: @starssums2\nTvoy ID: {uid}\nKarta: {CARD_NUMBER}\n\nSKRYTYY PROMOKOD (vidish tolko ty):\n{PROMO_CODE}\n\nIspolzovali: {used}/4", kb([[btn("👑 Владелец", "show_owner"), btn("🛠 Админ", "show_admin")], [btn("💰 Сколько заработал", "admin_earnings")], [btn("⚠️ Выдать предупреждение", "give_warn")], [btn("⛔ Забанить", "give_ban")], [btn("🔇 Выдать мут", "give_mute_only")], [btn("✅ Разбанить", "unban_user")], [btn("🔊 Снять мут", "unmute_user")], [btn("🌐 Язык / Til", "lang_change")],[btn("📋 Последние клиенты (ID)", "recent_users")], [btn("📋 Кто в муте / бане", "muted_list")], [btn("👁 Spectate — perepiski", "spectate")], [btn("⬅️ Назад", "back")]])); return
    if data == "spectate":
        if not has_perm(uid, "spectate"): answer_cb(cb, "Ty ne admin.", True); return
        _ch=load_json("chats.json", {}); _mp=load_json("user_map.json", {})
        _ids=list(_ch.keys())[-20:]
        if not _ids: edit(cid, mid, "👁 Spectate\n\nPoka nikto ne pisal.", kb([[btn("⬅️ Назад", "admin")]])); return
        rows=[]
        for _id in reversed(_ids):
            _u=_mp.get(str(_id), {}); _name=_u.get("name","") or _u.get("username","") or _id; rows.append([btn(f"👁 {_name} — ID {_id}", f"spectate_{_id}")])
        rows.append([btn("⬅️ Назад", "admin")]); edit(cid, mid, "👁 Spectate — perepiski\n\nVyberi, chyu perepisku s botom posmotret. Ty smotrish kak nablyudatel, ne s ego akkaunta.", kb(rows)); return
    if data.startswith("spectate_del_"):
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _tid=data[13:]; _ch=load_json("chats.json", {})
        if str(_tid) in _ch: del _ch[str(_tid)]; save_json("chats.json", _ch)
        edit(cid, mid, f"🗑 Perepiska ID {_tid} udalena iz Spectate.\n\nVazhno: eto udalilo tolko istoriyu v bote. Soobshcheniya v Telegram u klienta NE udalilis — ih mozhet udalit tolko sam klient.", kb([[btn("⬅️ Nazad k spisku", "spectate")], [btn("⬅️ Nazad", "admin")]])); return
    if data.startswith("spectate_edit_"):
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _tid=data[14:]; _ch=load_json("chats.json", {}).get(str(_tid), [])
        _bots=[(i,_m) for i,_m in enumerate(_ch) if _m.get("dir")=="OUT" and _m.get("mid")]
        if not _bots: edit(cid, mid, "U etogo klienta net soobshcheniy bota, kotorye mozhno izmenit. Novye soobshcheniya bota posle zapuska START18 budut s knopkoy izmeneniya.", kb([[btn("⬅️ Nazad", f"spectate_{_tid}")]])); return
        rows=[]
        for _i,_m in _bots[-8:]:
            _short=(_m.get("text","")[:25] or "soobshchenie").replace("\n"," ")
            rows.append([btn(f"✏️ {_short}", f"spectate_pickedit_{_tid}_{_i}")])
        rows.append([btn("⬅️ Nazad", f"spectate_{_tid}")]); edit(cid, mid, "✏️ Izmenit soobshchenie bota\n\nVyberi, kakoe soobshchenie bota izmenit u etogo cheloveka v Telegram. Izmenitsya pryamo u nego v chate.", kb(rows)); return
    if data.startswith("spectate_pickedit_"):
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _parts=data.split("_"); _tid=_parts[2]; _idx=int(_parts[3]); st["state"]="waiting_spectate_edit"; st["data"]={"spectate_to": _tid, "spectate_idx": _idx}; save_state(uid, st)
        _ch=load_json("chats.json", {}).get(str(_tid), []); _old=_ch[_idx].get("text","") if _idx < len(_ch) else ""
        edit(cid, mid, f"✏️ Izmenyaem soobshchenie bota\n\nBylo:\n{_old}\n\nNapishi NOVYY tekst. On zamenit eto soobshchenie u klienta v Telegram.", cancel_kb(uid)); return
    if data.startswith("spectate_reply_"):
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _tid=data[15:]; st["state"]="waiting_spectate_reply"; st["data"]={"spectate_to": _tid}; save_state(uid, st)
        edit(cid, mid, f"✉️ Otvet klientu ID {_tid} kak ADMIN\n\nNapishi tekst. Klient poluchit: 'Otvet admina: ...' — ot imeni ADMINA, ne ot svoego imeni.", cancel_kb(uid)); return
    if data.startswith("spectate_"):
        if not is_owner(uid): answer_cb(cb, "Tolko vladelec.", True); return
        _tid=data[9:]; _ch=load_json("chats.json", {}).get(str(_tid), []); _mp=load_json("user_map.json", {}); _u=_mp.get(str(_tid), {})
        _txt=f"👁 Spectate — perepiska s botom\n\nKlient: {_u.get('name','')} (@{_u.get('username','')})\nID: {_tid}\n\n"
        for _m in _ch[-20:]:
            _who="👤 Klient" if _m.get("dir")=="IN" else "🤖 Bot"; _txt+=f"{_who}: {_m.get('text','')}\n"
        if not _ch: _txt+="Poka net soobshcheniy."
        edit(cid, mid, _txt, kb([[btn("✉️ Otvetit kak ADMIN", f"spectate_reply_{_tid}")], [btn("✏️ Izmenit soobshchenie bota", f"spectate_edit_{_tid}")], [btn("🔄 Obnovit", f"spectate_{_tid}")], [btn("🗑 Udalit etu perepisku iz Spectate", f"spectate_del_{_tid}")], [btn("⬅️ Nazad k spisku", "spectate")], [btn("⬅️ Nazad", "admin")]])); return
    if data == "back":
        edit(cid, mid, "Выбери, что нужно:", main_kb(uid)); return
    if data == "lang_change":
        send(cid, "Выбери язык / Tilni tanla:", kb([[btn("🇷🇺 Русский", "lang_ru")], [btn("🇺🇿 Ozbekcha", "lang_uz")]])); return
    if data.startswith("lang_"):
        set_lang(uid, data[5:]); edit(cid, mid, "✅ Язык выбран! / Til tanlandi!", main_kb(uid))
        # для обычных - ещё и нижняя клавиатура на выбранном языке
        if uid != ADMIN_ID:
            lang = data[5:]
            txt = "Выбери, что нужно:" if lang=="ru" else "Nima kerakligini tanla:"
            send(cid, txt, main_reply_kb(uid))
        return
    if data == "buy":
        _it=list(PRICES.items()); rows=[[btn(f"⭐ {s} — {disc_price(p):,} sum", f"stars_{s}"), btn(f"⭐ {s2} — {disc_price(p2):,} sum", f"stars_{s2}")] for (s,p),(s2,p2) in zip(_it[0::2], _it[1::2])]; 
        
        rows.append([btn(f"⭐ {_it[-1][0]} — {disc_price(_it[-1][1]):,} sum", f"stars_{_it[-1][0]}")]); 
        
        rows.append([btn("⬅️ Назад", "back")]); _head="⭐ Выбери количество звёзд:\n\n🎁 СЕГОДНЯ СКИДКА −1 000 sum на всё!" if is_discount_day() else "⭐ Выбери количество звёзд:"; edit(cid, mid, _head, kb(rows)); return
    if data.startswith("stars_"):
        s = int(data.split("_")[1]); d["stars"] = s; d["price"] = disc_price(PRICES[s]); d["orig_price"] = PRICES[s]; d["item"] = f"{s} zvyozd"; st["state"] = "waiting_who"; st["data"] = d; save_state(uid, st)
        edit(cid, mid, f"Выбрал: ⭐ {s} звёзд — {price_text(PRICES[s])}\n\nKakoy akkaunt?\n\nNazhmi Na svoy akkaunt ili napishi akkaunt:", kb([[btn("👤 Sebe", "send_self")], [btn("👥 Drugу", "send_friend")], [btn("⬅️ Назад", "back")]])); return
    if data == "buy_nft":
        _it=list(NFTS_ORIGINAL.items()); rows=[[btn(f"💎 {v[0]} — {disc_price(v[1]+5000):,} sum", f"nft_{k}"), btn(f"💎 {v2[0]} — {disc_price(v2[1]+5000):,} sum", f"nft_{k2}")] for (k,v),(k2,v2) in zip(_it[0::2], _it[1::2])]
        if len(_it)%2: rows.append([btn(f"💎 {_it[-1][1][0]} — {disc_price(_it[-1][1][1]+5000):,} sum", f"nft_{_it[-1][0]}")])
        rows.append([btn("⬅️ Назад", "back")]); _h="💎 Vyberi NFT:\n\n🎁 СЕГОДНЯ СКИДКА −1 000 sum на всё!" if is_discount_day() else "💎 Vyberi NFT:"; edit(cid, mid, _h, kb(rows)); return
    if data.startswith("nft_"):
        _k=data[4:]; _name,_orig=NFTS_ORIGINAL.get(_k, ("NFT", 0)); _price=disc_price(_orig+5000); d["orig_price"]=_orig+5000; d["price"]=_price; d["item"]=f"💎 NFT {_name}"; st["state"]="waiting_who"; st["data"]=d; save_state(uid, st)
        edit(cid, mid, f"Vybral: 💎 NFT {_name} — {price_text(_orig+5000)}\n\nKakoy akkaunt?\n\nNazhmi Na svoy akkaunt ili napishi akkaunt:", kb([[btn("👤 Sebe", "send_self")], [btn("👥 Drugу", "send_friend")], [btn("⬅️ Назад", "back")]])); return
    if data == "buy_premium":
        rows = [[btn(f"👑 Premium {m} мес. — {disc_price(p):,} sum", f"prem_{m}")] for m, p in PREMIUM.items()]; rows.append([btn("⬅️ Назад", "back")]); _hp="👑 Выбери Premium:\n\n🎁 СЕГОДНЯ СКИДКА −1 000 sum на всё!" if is_discount_day() else "👑 Выбери Premium:"; edit(cid, mid, _hp, kb(rows)); return
    if data.startswith("prem_"):
        mth = int(data.split("_")[1]); d["premium_months"] = mth; d["price"] = disc_price(PREMIUM[mth]); d["orig_price"] = PREMIUM[mth]; d["item"] = f"Premium {mth} mes."; st["state"] = "waiting_who"; st["data"] = d; save_state(uid, st)
        edit(cid, mid, f"Выбрал: 👑 Premium {mth} мес. — {price_text(PREMIUM[mth])}\n\nAkkaunt otpravit?", kb([[btn("👤 Sebe", "send_self")], [btn("👥 Drugу", "send_friend")], [btn("⬅️ Назад", "back")]])); return
    if data == "send_friend":
        st["state"] = "waiting_friend"; save_state(uid, st)
        edit(cid, mid, f"👥 Drugу\n\nZakaz: {d.get('item')}\nSumma: {d.get('price',0):,} sum\n\nVvedi username druga:\nNaprimer: @username", cancel_kb(uid)); return
    if data == "send_self":
        d["username"] = f"@{user.get('username','')}"; st["state"] = "waiting_pay"; save_state(uid, st)
        edit(cid, mid, f"Akkaunt: svoy akkaunt ({d['username']})\nZakaz: {d.get('item')}\nSumma: {d.get('price',0):,} sum\n💰 Tvoy balans: {get_balance(uid):,} sum\n\nVyberi sposob oplaty:", pay_kb(uid, d)); return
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
        d["unique_amount"]=base+add; d["topup_unique"]=base+add; d["expires"]=time.time()+180; d["order_no"]=topup_no_new(); st["state"]="waiting_topup_receipt"; st["data"]=d; save_state(uid, st)
        edit(cid, mid, f"📦 POPOLNENIE №{d['order_no']}\n\nOplati tochno etu summu: {base+add:,} sum\n\nKarta: {CARD_NUMBER}\nSposob: {method}\nPополнение баланса\n\nU tebya 3 minuty, chtoby oplatit i prislat FOTO cheka syuda.", cancel_kb(uid)); return
    if data.startswith("confirm_topup_"):
        buyer=data[14:]; pend=load_json("pending_topups.json", {}); info=pend.pop(buyer, {}); save_json("pending_topups.json", pend)
        amt=info.get("amount",0); newbal=add_balance(int(buyer), amt); _th=load_json("topups_history.json", []); _th.append({"user_id": int(buyer), "amount": amt, "time": time.time()}); save_json("topups_history.json", _th)
        try: send(int(buyer), f"📦 POPOLNENIE №{info.get('order_no', '?')}\n✅ Zakaz prinyat, podozhdi 1 minutu.\n\nBalans popolnen: +{amt:,} sum\nTeper na balanse: {newbal:,} sum\nMozhesh pokupat s balansa.", main_kb(int(buyer)))
        except: pass
        edit(cid, mid, f"BALANS POPOLNEN\n\nKlient: {info.get('name')} ({info.get('username')})\nSumma: {amt:,} sum\nTeper balans: {newbal:,} sum", None); return
    if data.startswith("reject_topup_"):
        buyer=data[13:]; pend=load_json("pending_topups.json", {}); info=pend.pop(buyer, {}); save_json("pending_topups.json", pend)
        # esli platil s balansa - vozvrashchaem dengi
        for _o in load_json("orders.json", []):
            if str(_o.get("user_id"))==str(buyer) and _o.get("payment")=="Balans" and _o.get("item")==info.get("item") and _o.get("status")!="Vozvrat na balans":
                add_balance(int(buyer), info.get("price",0)); _o["status"]="Vozvrat na balans"; save_json("orders.json", load_json("orders.json", [])); break
        try: send(int(buyer), "ZAKAZ OTMENYON\nAdmin - Starssum\n\nPrichina: oplata ne naydena.\nEsli ty uzhe oplatil, prishli foto cheka eshchyo raz ili napishi v podderzhku.", main_kb(int(buyer)))
        except: pass
        edit(cid, mid, f"POPOLNENIE OTKLONENO\n\nKlient: {info.get('name')}\nSumma: {info.get('amount',0):,} sum\nPrichina: oplata ne naydena.", None); return
    if data == "promo":
        st["state"] = "waiting_promo"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "🎁 Введи промокод:", cancel_kb(uid)); return
    if data == "support":
        st["state"] = "waiting_support"; st["data"] = {}; save_state(uid, st); edit(cid, mid, "💬 Поддержка\n\nNapishi syuda — admin otvetit tebe pryamo zdes, v etom chate.\n\nIli napishi emu sam:", kb([[webapp_btn("✉️ @starssums1", "https://t.me/starssums1")], [webapp_btn("✉️ @starssums2", "https://t.me/starssums2")], [btn("⬅️ Назад", "back")]])); return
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
        pend=load_json("pending_receipts.json", {}); pend[str(uid)]={"item": d.get("item",""), "name": user.get("first_name",""), "username": d.get("username") or f"@{user.get('username','')}", "price": price, "order_no": d.get("order_no")}; save_json("pending_receipts.json", pend)
        clear_state(uid)
        # klientu - kak pri obychnoy pokupke
        d["order_no"]=order_no_new()
        send(cid, f"📦 ZAKAZ №{d['order_no']}\n\n✅ Oplata s balansa proshla!\n\nZakaz: {d.get('item')}\nSumma: {price:,} sum\nSpisano s balansa. Ostalos: {bal-price:,} sum\n\nStatus: ozhidanie.\nAdmin seychas proveryaet i otpravit tebe zakaz. Podozhdi 1 minutu.")
        # adminu - chelovek oplatil, zhdyot popolnenie
        to_admin(f"📦 ZAKAZ №{d.get('order_no')}\nOPLATA S BALANSA - ZHDET POPOLNENIYA\n\nKlient: {user.get('first_name','')} ({d.get('username') or '@'+user.get('username','')})\nID: {uid}\nZakaz: {d.get('item')}\nSumma: {price:,} sum\nOplata: s balansa (spisano, ostalos {bal-price:,} sum)\n\nOtprav emu zakaz i nazhmi knopku.")
        send(ADMIN_ID, f"Podtverdi zakaz ot {uid}:\n{d.get('item')} - {price:,} sum (s balansa)", kb([[btn("✅ Подтвердить заказ", f"confirm_{uid}")], [btn("❌ Отклонить заказ", f"reject_{uid}")]]))
        return
    if data.startswith("pay_"):
        method = data[4:]; d["payment_method"] = method
        # unikalnaya summa +1 +2 +3
        used = used_unique(); base = d.get("price", 0); add = 1
        while (base + add) in used: add += 1
        d["unique_amount"] = base + add; d["price"] = base + add; d["expires"] = time.time() + 180; d["order_no"] = order_no_new(); st["state"] = "waiting_receipt"; st["data"] = d; save_state(uid, st)
        edit(cid, mid, f"📦 ZAKAZ №{d['order_no']}\n\nOplati tochno etu summu: {base+add:,} sum\n\nKarta: {CARD_NUMBER}\nSposob: {method}\nAkkaunt: {d.get('username')}\nZakaz: {d.get('item')}\n\nU tebya 3 minuty, chtoby oplatit i prislat FOTO cheka syuda.\n\nEsli prishlyosh ne foto cheka, a tekst / stiker - poluchish preduprezhdenie.", cancel_kb(uid)); return
    if data.startswith("confirm_"):
        buyer = data[8:]; pend = load_json("pending_receipts.json", {}); info = pend.pop(buyer, {}); save_json("pending_receipts.json", pend)
        o = load_json("orders.json", [])
        for x in reversed(o):
            if str(x.get("user_id")) == str(buyer) and x.get("item") == info.get("item"): x["status"] = "Podtverzhdyon"; break
        save_json("orders.json", o)
        try: send(int(buyer), f"📦 ZAKAZ №{info.get('order_no', '?')}\n\nVash zakaz prinyat!\n\nStatus: podtverzhdyon.\nPodozhdi 1 minutu, seychas my otpravim tebe tvoy zakaz.", main_kb(int(buyer)))
        except: pass
        edit(cid, mid, f"📦 ZAKAZ №{info.get('order_no', '?')}\nZAKAZ PODTVERZHDYON\n\nKlient: {info.get('name')} ({info.get('username')})\nZakaz: {info.get('item')}\nSumma: {info.get('price',0):,} sum", None); return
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
        try: send(int(buyer), f"📦 ZAKAZ №{info.get('order_no', '?')}\nZAKAZ OTMENYON\nAdmin - Starssum\n\nPrichina: oplata ne naydena.\n\nMy proverili oplatu, no ne nashli eyo. Esli ty uzhe oplatil, prishli syuda foto cheka eshchyo raz ili napishi v podderzhku.", main_kb(int(buyer)))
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

NEWYEAR_TEXT = """
🎄🎆 С Новым Годом 2027! 🎆🎄

Дорогой друг!

Поздравляем тебя с наступающим Новым Годом 2027! 🎉

Пусть в новом году у тебя будет:
✨ Здоровье — самое главное, береги себя и близких
💰 Достаток — пусть деньги приходят легко и остаются надолго
⭐ Удача — во всём: в учёбе, в работе, в любви
❤️ Любовь и дружба — рядом только верные люди
🎁 Исполнение желаний — пусть сбудется то, о чём ты давно мечтаешь

Спасибо, что ты с нами! Ты — лучший клиент! 🙏

С любовью, твой Starssum ⭐
@starssums1 | @starssums2

---

🎄🎆 Yangi Yilingiz bilan 2027! 🎆🎄

Aziz do‘stim!

Sizni kirib kelayotgan 2027 Yangi Yil bilan tabriklaymiz! 🎉

Yangi yilda sizda bo‘lsin:
✨ Sog‘liq — eng muhimi, o‘zingizni va yaqinlaringizni asrang
💰 Boylik — pullar oson kelib, uzoq qolsin
⭐ Omad — hamma joyda: o‘qishda, ishda, muhabbatda
❤️ Muhabbat va do‘stlik — yoningizda faqat sodiq insonlar bo‘lsin
🎁 Orzular ushalishi — uzoqdan beri orzu qilganingiz amalga oshsin

Biz bilan ekaningiz uchun rahmat! Siz — eng zo‘r mijozsiz! 🙏

Sevgi bilan, sizning Starssum ⭐
@starssums1 | @starssums2
"""

def is_discount_day():
    try:
        import datetime as _dt; _n=_dt.datetime.now(); return _n.year==2026 and _n.month==12 and _n.day==31
    except: return False
def disc_price(orig):
    try: return max(0, int(orig)-1000) if is_discount_day() else int(orig)
    except: return orig
def strike(s):
    return "".join(ch + "\u0336" for ch in str(s))
def price_text(orig):
    if is_discount_day():
        _d=disc_price(orig); return f"{strike(f'{orig:,}')} { _d:,} sum"
    return f"{orig:,} sum"
DISCOUNT_TEXT = """🎁🎄 СЕГОДНЯ У НАС СКИДКИ НА ВСЁ! 🎄🎁

Сегодня, 31 декабря — у нас скидки на ВСЁ! 🔥

−1 000 sum на каждый товар!

⭐ Звёзды, 💎 NFT, 👑 Premium — всё дешевле на 1 000 sum!

Пример:
⭐ 50 звёзд — было 12,350 sum, сегодня 11,350 sum!

Успей! Скидка только СЕГОДНЯ, 31 декабря! Завтра цены вернутся обратно!

🎄 С Новым Годом 2027! 🎄
"""
def check_discount():
    try:
        if not is_discount_day(): return
        _sent=load_json("discount_sent.json", {})
        if _sent.get("2026"): return
        _sent["2026"]=True; save_json("discount_sent.json", _sent)
        _ids=set()
        for _x in all_users_list(): _ids.add(str(_x.get("id")))
        for _x in load_json("user_map.json", {}).values(): _ids.add(str(_x.get("id")))
        for _id in list(_ids):
            if not _id or _id=="None": continue
            try: send(int(_id), DISCOUNT_TEXT, main_kb(int(_id)))
            except: pass
            time.sleep(0.1)
    except Exception as e:
        print("Discount oshibka:", e)
def check_newyear():
    try:
        import datetime as _dt
        _now=_dt.datetime.now()
        if not (_now.year==2026 and _now.month==12 and _now.day==31): return
        _sent=load_json("newyear_sent.json", {})
        if _sent.get("2026"): return
        _sent["2026"]=True; save_json("newyear_sent.json", _sent)
        _ids=set()
        for _x in all_users_list(): _ids.add(str(_x.get("id")))
        for _x in load_json("user_map.json", {}).values(): _ids.add(str(_x.get("id")))
        for _id in list(_ids):
            if not _id or _id=="None": continue
            try: send(int(_id), NEWYEAR_TEXT, main_kb(int(_id)))
            except: pass
            time.sleep(0.1)
    except Exception as e:
        print("NewYear oshibka:", e)
def main():
    if not BOT_TOKEN or "VSTAV" in BOT_TOKEN:
        print("VSTAV TOKEN V 3-YU STROCHKU: BOT_TOKEN = ..."); return
    print("Bot zapushchen! Rabotaet v Pydroid. Ne zakryvay Pydroid, derzhi ekran vklyuchyonnym.")
    print("Dlya 3+ chasov: zaryadka + ekran ne gasit + ne svorachivat Pydroid.")
    offset = 0
    import time as _tm
    _last_beat = _tm.time()
    while True:
        try:
            r = api("getUpdates", {"offset": offset, "timeout": 30})
            if r.get("ok"):
                for u in r.get("result", []):
                    offset = u["update_id"] + 1
                    if "message" in u: handle_message(u["message"])
                    elif "callback_query" in u: handle_callback(u["callback_query"])
            else:
                print("getUpdates ne ok, probuyu snova..."); time.sleep(3); continue
            check_expired()
            check_newyear()
            check_discount()
            # heartbeat — kazhdye 5 min pechat, chto bot zhivoy
            if _tm.time() - _last_beat > 300:
                _last_beat = _tm.time(); print("Bot zhivoy, rabotayu... ", _tm.strftime("%H:%M:%S"))
        except Exception as e:
            print("Oshibka, perezapuskayu cherez 5 sek:", e); time.sleep(5)
if __name__ == "__main__": main()
