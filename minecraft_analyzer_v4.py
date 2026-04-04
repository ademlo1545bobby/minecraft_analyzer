#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# ═══════════════════════════════════════════════════════════════
#   Minecraft Analyzer  v4.0
#   Java & Bedrock/PE  |  TR / EN / DE
#   Tasarım & Geliştirme: adem1545
# ═══════════════════════════════════════════════════════════════

import socket, json, struct, time, os, sys, datetime
import threading, random, math

# ──────────────────────────────────────────────────────────────
#  RENK / TERMINAL
# ──────────────────────────────────────────────────────────────
class C:
    R="\033[0m"; BD="\033[1m"; DIM="\033[2m"; IT="\033[3m"
    RED="\033[91m"; GRN="\033[92m"; YLW="\033[93m"
    BLU="\033[94m"; MAG="\033[95m"; CYN="\033[96m"; WHT="\033[97m"
    ORG="\033[38;5;214m"; LIM="\033[38;5;154m"; SKY="\033[38;5;39m"
    PNK="\033[38;5;205m"; GLD="\033[38;5;220m"; TRQ="\033[38;5;51m"

def clr():
    sys.stdout.write("\033[H\033[2J\033[3J")
    sys.stdout.flush()


# ──────────────────────────────────────────────────────────────
#  ANİMASYONLU LOGO
# ──────────────────────────────────────────────────────────────
LOGO_LINES = [
    r"",
    r"   █████╗ ██████╗ ███████╗███╗   ███╗   ██╗███████╗ ██╗  ██╗ ███████╗",
    r"  ██╔══██╗██╔══██╗██╔════╝████╗ ████║   ██║██╔════╝ ██║  ██║ ██╔════╝",
    r"  ███████║██║  ██║█████╗  ██╔████╔██║   ██║███████╗ ███████║ ███████╗ ",
    r"  ██╔══██║██║  ██║██╔══╝  ██║╚██╔╝██║   ██║╚════██║ ╚════██║ ╚════██║",
    r"  ██║  ██║██████╔╝███████╗██║ ╚═╝ ██║   ██║███████║      ██║ ███████║",
    r"  ╚═╝  ╚═╝╚═════╝ ╚══════╝╚═╝     ╚═╝   ╚═╝╚══════╝      ╚═╝ ╚══════╝",
    r"",
    r"        ╔══╗  ███████╗   ╔══╗  ███████╗  Minecraft Analyzer v4",
    r"        ║██║  ╚════██║   ║██║  ╚════██║  ─────────────────────",
    r"        ║██║      ██╔╝   ║██║      ██╔╝  Java  &  Bedrock / PE",
    r"        ╚══╝      ██║    ╚══╝      ██║   ─────────────────────",
    r"                  ╚═╝              ╚═╝   by adem1545           ",
    r"",
]

WAVE_COLORS = [C.CYN, C.SKY, C.BLU, C.MAG, C.PNK, C.GLD, C.YLW, C.LIM, C.GRN, C.TRQ]
GLITCH_CHARS = "▓▒░█▄▀■□▪▫◆◇★☆"

def _render_logo_frame(reveal_pct=1.0, glitch=False):
    """Logo satırlarını belirli açılma yüzdesiyle çizer."""
    COLS = [C.CYN, C.TRQ, C.SKY, C.MAG, C.PNK, C.GLD, C.YLW, C.LIM, C.GRN, C.ORG]
    total_lines = len(LOGO_LINES)
    reveal_up_to = int(total_lines * reveal_pct)
    for li, line in enumerate(LOGO_LINES):
        if li > reveal_up_to:
            print()
            continue
        colored = ""
        for ci, ch in enumerate(line):
            if glitch and ch != " " and random.random() < 0.06:
                gc = random.choice(GLITCH_CHARS)
                colored += f"{C.RED}{gc}"
            else:
                idx = (ci + li * 3) % len(COLS)
                colored += f"{COLS[idx]}{ch}"
        colored += C.R
        print(colored)

def _logo_footer():
    print(f"\n  {C.GLD}╔{'═'*62}╗{C.R}")
    print(f"  {C.GLD}║{C.R}  {C.WHT}{C.BD}⛏  ANALYZER  v4.0{C.R}  "
          f"{C.DIM}│{C.R}  {C.CYN}Java & Bedrock/PE{C.R}  "
          f"{C.DIM}│{C.R}  {C.GLD}by adem1545{C.R}  {C.GLD}║{C.R}")
    print(f"  {C.GLD}╚{'═'*62}╝{C.R}")

def animated_logo(frames=24):
    """
    3 aşamalı animasyon:
      1) Typewriter — logo satırları yukarıdan aşağı açılır
      2) Glitch     — kırmızı bozulma efekti
      3) Temizleme  — normal renkli sabit logo
    """
    total = len(LOGO_LINES)
    # Faz 1: satır satır açılış
    for step in range(total + 1):
        clr()
        pct = step / max(total, 1)
        _render_logo_frame(reveal_pct=pct, glitch=False)
        _logo_footer()
        time.sleep(0.04)
    # Faz 2: glitch titremesi
    for _ in range(8):
        clr()
        _render_logo_frame(reveal_pct=1.0, glitch=True)
        _logo_footer()
        time.sleep(0.05)
        clr()
        _render_logo_frame(reveal_pct=1.0, glitch=False)
        _logo_footer()
        time.sleep(0.04)
    # Faz 3: parlama — renk dalgası son bir kez
    for frame in range(6):
        clr()
        _render_logo_frame(reveal_pct=1.0, glitch=False)
        _logo_footer()
        time.sleep(0.06)

def static_logo():
    """Panel içi sabit logo."""
    clr()
    _render_logo_frame(reveal_pct=1.0, glitch=False)
    _logo_footer()

# ──────────────────────────────────────────────────────────────
#  SORGU SPINNER
# ──────────────────────────────────────────────────────────────
SPIN = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
spin_idx = 0

def spin_char():
    global spin_idx
    c = SPIN[spin_idx % len(SPIN)]
    spin_idx += 1
    return c

# ──────────────────────────────────────────────────────────────
#  DİL PAKETLERİ
# ──────────────────────────────────────────────────────────────
LANG = {
"TR":{
    "sel_lang":"Dil Seçin / Select Language / Sprache wählen",
    "lang_opts":["[1] Türkçe","[2] English","[3] Deutsch"],
    "sel_ed":"Sürüm seçin:",
    "ed_opts":["[1] Java Edition (PC)","[2] Bedrock / PE (Mobil)","[3] Her İkisi  ➜  2x Analiz"],
    "enter_ip":"Sunucu IP: ",
    "port_j":"Java Port (varsayılan 25565): ",
    "port_b":"Bedrock Port (varsayılan 19132): ",
    "querying":"Sorgulanıyor",
    "status":"DURUM","server":"SUNUCU","version":"VERSİYON",
    "proto":"Protokol","ping":"PİNG","players":"OYUNCU","max":"Maks",
    "motd":"MOTD","favicon":"FAVİCON","online":"Çevrimiçi","offline":"Çevrimdışı",
    "error":"HATA","visible":"Görünen Oyuncular","graph":"Oyuncu Grafiği",
    "trend":"Trend","rising":"▲ Artıyor","falling":"▼ Azalıyor","stable":"● Sabit",
    "uptime":"Çalışma Süresi","avg_ping":"Ort.Ping","min_ping":"Min",
    "max_ping":"Maks","pkt_loss":"Paket Kaybı","cycle":"Döngü",
    "saved":"Kayıt","quit":"Çıkış: q + Enter","refresh":"10sn'de bir güncellenir",
    "java_ed":"Java Edition","bed_ed":"Bedrock/PE Edition","both_ed":"2x Analiz",
    "gamemode":"Oyun Modu","map_name":"Harita",
    "conn_attempts":"Bağlantı Denemesi","avg_players":"Ort.Oyuncu",
    "peak_players":"Tepe Oyuncu","total_checks":"Toplam Kontrol",
    "srv_score":"Sunucu Skoru","response_ok":"Başarılı Yanıt",
},
"EN":{
    "sel_lang":"Dil Seçin / Select Language / Sprache wählen",
    "lang_opts":["[1] Türkçe","[2] English","[3] Deutsch"],
    "sel_ed":"Select edition:",
    "ed_opts":["[1] Java Edition (PC)","[2] Bedrock / PE (Mobile)","[3] Both  ➜  2x Analysis"],
    "enter_ip":"Server IP: ",
    "port_j":"Java Port (default 25565): ",
    "port_b":"Bedrock Port (default 19132): ",
    "querying":"Querying",
    "status":"STATUS","server":"SERVER","version":"VERSION",
    "proto":"Protocol","ping":"PING","players":"PLAYERS","max":"Max",
    "motd":"MOTD","favicon":"FAVICON","online":"Online","offline":"Offline",
    "error":"ERROR","visible":"Visible Players","graph":"Player Graph",
    "trend":"Trend","rising":"▲ Rising","falling":"▼ Falling","stable":"● Stable",
    "uptime":"Uptime","avg_ping":"Avg.Ping","min_ping":"Min",
    "max_ping":"Max","pkt_loss":"Packet Loss","cycle":"Cycle",
    "saved":"Saved","quit":"Quit: q + Enter","refresh":"Updates every 10s",
    "java_ed":"Java Edition","bed_ed":"Bedrock/PE Edition","both_ed":"2x Analysis",
    "gamemode":"Game Mode","map_name":"Map",
    "conn_attempts":"Connection Attempts","avg_players":"Avg.Players",
    "peak_players":"Peak Players","total_checks":"Total Checks",
    "srv_score":"Server Score","response_ok":"Successful Responses",
},
"DE":{
    "sel_lang":"Dil Seçin / Select Language / Sprache wählen",
    "lang_opts":["[1] Türkçe","[2] English","[3] Deutsch"],
    "sel_ed":"Edition wählen:",
    "ed_opts":["[1] Java Edition (PC)","[2] Bedrock / PE (Mobil)","[3] Beide  ➜  2x Analyse"],
    "enter_ip":"Server-IP: ",
    "port_j":"Java-Port (Standard 25565): ",
    "port_b":"Bedrock-Port (Standard 19132): ",
    "querying":"Abfragen",
    "status":"STATUS","server":"SERVER","version":"VERSION",
    "proto":"Protokoll","ping":"PING","players":"SPIELER","max":"Max",
    "motd":"MOTD","favicon":"FAVICON","online":"Online","offline":"Offline",
    "error":"FEHLER","visible":"Sichtbare Spieler","graph":"Spieler-Grafik",
    "trend":"Trend","rising":"▲ Steigend","falling":"▼ Fallend","stable":"● Stabil",
    "uptime":"Laufzeit","avg_ping":"Ø Ping","min_ping":"Min",
    "max_ping":"Max","pkt_loss":"Paketverlust","cycle":"Zyklus",
    "saved":"Gespeichert","quit":"Beenden: q + Enter","refresh":"Alle 10s aktualisiert",
    "java_ed":"Java Edition","bed_ed":"Bedrock/PE Edition","both_ed":"2x Analyse",
    "gamemode":"Spielmodus","map_name":"Karte",
    "conn_attempts":"Verbindungsversuche","avg_players":"Ø Spieler",
    "peak_players":"Spitzen-Spieler","total_checks":"Gesamt-Prüfungen",
    "srv_score":"Server-Score","response_ok":"Erfolgreiche Antworten",
},
}

# ──────────────────────────────────────────────────────────────
#  VARINT / TCP YARDIMCILARI  (Java)
# ──────────────────────────────────────────────────────────────
def pack_vi(v):
    o=b""
    while True:
        p=v&0x7F; v>>=7
        if v: p|=0x80
        o+=bytes([p])
        if not v: break
    return o

def unpack_vi(s):
    r=sh=0
    while True:
        b=s.recv(1)
        if not b: raise ConnectionError("EOF")
        b=b[0]; r|=(b&0x7F)<<sh; sh+=7
        if not(b&0x80): break
    return r

def recv_n(s,n):
    buf=b""
    while len(buf)<n:
        c=s.recv(n-len(buf))
        if not c: raise ConnectionError("EOF")
        buf+=c
    return buf

def clean_motd(t):
    if isinstance(t,dict):
        p=[t.get("text","")]
        for x in t.get("extra",[]): p.append(clean_motd(x))
        return "".join(p)
    r,i="",0
    while i<len(t):
        if t[i]=="§" and i+1<len(t): i+=2
        else: r+=t[i]; i+=1
    return r.strip()

# ──────────────────────────────────────────────────────────────
#  JAVA SORGULAMA  (3 deneme, artan timeout)
# ──────────────────────────────────────────────────────────────
def query_java(host, port):
    timeouts = [4, 6, 9]
    last_err = "?"
    for attempt, timeout in enumerate(timeouts):
        t0 = time.time()
        try:
            with socket.create_connection((host, port), timeout=timeout) as s:
                host_bytes = host.encode("utf-8")
                pl  = pack_vi(0x00)+pack_vi(764)+pack_vi(len(host_bytes))+host_bytes
                pl += struct.pack(">H", port)+pack_vi(1)
                s.sendall(pack_vi(len(pl))+pl)
                s.sendall(b"\x01\x00")
                unpack_vi(s); unpack_vi(s)
                sl = unpack_vi(s)
                raw = recv_n(s, sl)
            ping = round((time.time()-t0)*1000)
            d    = json.loads(raw.decode("utf-8","replace"))
            pl_d = d.get("players",{})
            v_d  = d.get("version",{})
            return {
                "edition":"java","ok":True,
                "version"    : v_d.get("name","?"),
                "protocol"   : v_d.get("protocol","?"),
                "players"    : pl_d.get("online",0),
                "max_players": pl_d.get("max",0),
                "ping"       : ping,
                "motd"       : clean_motd(d.get("description","")),
                "favicon"    : bool(d.get("favicon")),
                "sample"     : [p["name"] for p in pl_d.get("sample",[])],
                "gamemode"   : None,
                "map_name"   : None,
                "attempts"   : attempt+1,
                "error"      : None,
            }
        except Exception as e:
            last_err = str(e)
            if attempt < 2: time.sleep(0.5*(attempt+1))
    return {"edition":"java","ok":False,"error":last_err,
            "players":0,"ping":None,"attempts":3,
            "version":"?","protocol":"?","max_players":0,
            "motd":"","favicon":False,"sample":[],"gamemode":None,"map_name":None}

# ──────────────────────────────────────────────────────────────
#  BEDROCK/PE SORGULAMA  (RakNet UDP, 3 deneme)
# ──────────────────────────────────────────────────────────────
RAKNET_MAGIC = b'\x00\xff\xff\x00\xfe\xfe\xfe\xfe\xfd\xfd\xfd\xfd\x12\x34\x56\x78'

def query_bedrock(host, port):
    timeouts = [4, 6, 9]
    last_err = "?"
    for attempt, timeout in enumerate(timeouts):
        t0 = time.time()
        try:
            guid  = random.getrandbits(64).to_bytes(8,"little")
            ts    = int(time.time()*1000).to_bytes(8,"little")
            pkt   = bytes([0x01]) + ts + RAKNET_MAGIC + guid
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.settimeout(timeout)
            s.sendto(pkt, (host, port))
            resp, _ = s.recvfrom(65535)
            s.close()
            ping = round((time.time()-t0)*1000)
            if len(resp) < 35 or resp[0] != 0x1C:
                raise ValueError("Bad response")
            slen = struct.unpack(">H", resp[33:35])[0]
            motd_raw = resp[35:35+slen].decode("utf-8","replace")
            pts = motd_raw.split(";")
            def _p(i,d=""): return pts[i] if len(pts)>i else d
            return {
                "edition":"bedrock","ok":True,
                "version"    : f"{_p(0,'MCPE')} {_p(3,'?')}",
                "protocol"   : _p(2,"?"),
                "players"    : int(_p(4,"0")) if _p(4,"0").isdigit() else 0,
                "max_players": int(_p(5,"0")) if _p(5,"0").isdigit() else 0,
                "ping"       : ping,
                "motd"       : _p(1, motd_raw),
                "favicon"    : False,
                "sample"     : [],
                "gamemode"   : _p(8,"?"),
                "map_name"   : _p(7,"?"),
                "attempts"   : attempt+1,
                "error"      : None,
            }
        except Exception as e:
            last_err = str(e)
            try: s.close()
            except: pass
            if attempt < 2: time.sleep(0.5*(attempt+1))
    return {"edition":"bedrock","ok":False,"error":last_err,
            "players":0,"ping":None,"attempts":3,
            "version":"?","protocol":"?","max_players":0,
            "motd":"","favicon":False,"sample":[],"gamemode":"?","map_name":"?"}

# ──────────────────────────────────────────────────────────────
#  İSTATİSTİK
# ──────────────────────────────────────────────────────────────
class Stats:
    MAX = 40
    def __init__(self):
        self.pings=[]; self.history=[]; self.ok=0; self.total=0
        self.start=time.time(); self.peak=0
    def record(self, r):
        self.total += 1
        if r["ok"]:
            self.ok += 1
            if r["ping"] is not None:
                self.pings.append(r["ping"])
                if len(self.pings)>self.MAX: self.pings.pop(0)
            c = r["players"] or 0
            self.peak = max(self.peak, c)
            ts = datetime.datetime.now().strftime("%H:%M")
            self.history.append((ts,c))
            if len(self.history)>self.MAX: self.history.pop(0)
    def ping_stats(self):
        if not self.pings: return "-","-","-"
        avg=round(sum(self.pings)/len(self.pings))
        return avg, min(self.pings), max(self.pings)
    def pkt_loss(self):
        if self.total==0: return 0.0
        return round((self.total-self.ok)/self.total*100,1)
    def uptime(self):
        toplam=int(time.time()-self.start); saat,kalan=divmod(toplam,3600); dakika,saniye=divmod(kalan,60)
        return f"{saat:02d}:{dakika:02d}:{saniye:02d}"
    def avg_players(self):
        if not self.history: return 0
        return round(sum(c for _,c in self.history)/len(self.history),1)
    def trend(self):
        if len(self.history)<4: return "stable"
        recent=[c for _,c in self.history[-6:]]
        d=recent[-1]-recent[0]
        return "up" if d>0 else "down" if d<0 else "stable"
    def score(self):
        """0-100 sunucu skoru: uptime + ping + kayıp"""
        if self.total==0: return 0
        s_uptime = min(100, self.ok/max(self.total,1)*100)
        pings = self.pings
        s_ping = max(0, 100-((sum(pings)/len(pings))/5)) if pings else 50
        s_loss = max(0, 100-self.pkt_loss()*10)
        return round((s_uptime*0.4 + s_ping*0.35 + s_loss*0.25))
    def graph(self):
        if len(self.history)<2: return ""
        counts=[c for _,c in self.history[-30:]]
        mx=max(counts) if max(counts)>0 else 1
        BAR="▁▂▃▄▅▆▇█"
        out=""
        for c in counts:
            idx=min(int(c/mx*7),7)
            col=C.GRN if idx>=5 else C.YLW if idx>=2 else C.RED
            out+=f"{col}{BAR[idx]}{C.R}"
        return out

# ──────────────────────────────────────────────────────────────
#  KAYIT  (3 farklı konum dener, ilk başarıyı kullanır)
# ──────────────────────────────────────────────────────────────
SAVE_DIRS = [
    os.path.expanduser("~/adem1545/kayitlar"),
    "/storage/emulated/0/adem1545/kayitlar",
    "/sdcard/adem1545/kayitlar",
    "/tmp/adem1545/kayitlar",
]

def ensure_save_dir():
    for d in SAVE_DIRS:
        try:
            os.makedirs(d, exist_ok=True)
            # Yazma testi
            test = os.path.join(d, ".write_test")
            with open(test,"w") as f: f.write("ok")
            os.remove(test)
            return d
        except Exception:
            continue
    return None

_save_dir_cache = None

# ── LOG 1: adem1545_YYYY-MM-DD.log  (düz metin, panelin adı)
# ── LOG 2: sunucu_ip_cXXXX.json     (detaylı JSON, sunucu adı)

def _panel_log_path(kayit_dizini):
    """Panel adıyla günlük .log dosyası yolu — adem1545_2026-04-04.log"""
    gun = datetime.date.today().isoformat()
    return os.path.join(kayit_dizini, f"adem1545_{gun}.log")

def _json_log_path(kayit_dizini, host, cycle):
    """Sunucu IP adıyla JSON dosyası yolu — sunucu_ip_c0001_timestamp.json"""
    temiz = host.replace('.','_').replace(':','_')
    return os.path.join(kayit_dizini, f"{temiz}_c{cycle:04d}_{int(time.time())}.json")

def save_record(data_list, host, java_port, bedrock_port, cycle):
    """
    İKİ ayrı log dosyası yazar:
      1) adem1545_YYYY-MM-DD.log  → panelin adıyla, okunabilir düz metin
      2) sunucu_ip_cXXXX.json     → sunucunun adıyla, detaylı JSON
    Her ikisi de IP ve port bilgisini içerir.
    """
    global _save_dir_cache
    if _save_dir_cache is None:
        _save_dir_cache = ensure_save_dir()
    if _save_dir_cache is None:
        return None, "(kayıt dizini bulunamadı)"

    # Her edition sonucuna kendi portunu ekle
    zengin = []
    for sonuc in data_list:
        port = java_port if sonuc.get("edition") == "java" else bedrock_port
        zengin.append({**sonuc, "port": port})

    zaman_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # ── LOG 1 ─────────────────────────────────────────────────────────────
    log1_yolu = None
    try:
        log1_yolu = _panel_log_path(_save_dir_cache)
        satirlar  = [
            f"{'─'*60}",
            f"[adem1545 Minecraft Analyzer v4]  Döngü #{cycle}",
            f"Zaman      : {zaman_str}",
            f"Sunucu     : {host}",
            f"Java Port  : {java_port}",
            f"Bedrock Port: {bedrock_port}",
        ]
        for sonuc in zengin:
            ed   = sonuc.get("edition","?").upper()
            durum = "ONLINE" if sonuc.get("ok") else "OFFLINE"
            satirlar.append(f"  [{ed}] {durum}"
                            + (f"  Oyuncu:{sonuc.get('players',0)}/{sonuc.get('max_players',0)}"
                               f"  Ping:{sonuc.get('ping','-')}ms"
                               f"  Versiyon:{sonuc.get('version','?')}"
                               if sonuc.get("ok") else
                               f"  Hata:{sonuc.get('error','?')[:40]}"))
        satirlar.append("")
        with open(log1_yolu, "a", encoding="utf-8") as dosya:
            dosya.write("\n".join(satirlar) + "\n")
    except Exception as hata1:
        log1_yolu = f"(log1 hatası: {hata1})"

    # ── LOG 2 ─────────────────────────────────────────────────────────────
    log2_yolu = None
    try:
        log2_yolu = _json_log_path(_save_dir_cache, host, cycle)
        kayit = {
            "arac"         : "Minecraft Analyzer v4 by adem1545",
            "host"         : host,
            "java_port"    : java_port,
            "bedrock_port" : bedrock_port,
            "cycle"        : cycle,
            "timestamp"    : zaman_str,
            "kayit_dizini" : _save_dir_cache,
            "results"      : zengin,
        }
        with open(log2_yolu, "w", encoding="utf-8") as dosya:
            json.dump(kayit, dosya, ensure_ascii=False, indent=2)
    except Exception as hata2:
        log2_yolu = f"(log2 hatası: {hata2})"

    return log1_yolu, log2_yolu

# ──────────────────────────────────────────────────────────────
#  PANEL ÇİZ
# ──────────────────────────────────────────────────────────────
def draw_panel(results, stats_map, T, cycle, log1_yolu, log2_yolu, host, is_both):
    static_logo()
    W=62
    SEP  = f"  {C.GLD}{'═'*W}{C.R}"
    THIN = f"  {C.DIM}{'─'*W}{C.R}"

    if is_both:
        print(f"  {C.GLD}{C.BD}⬡  {T['both_ed']}  │  {host}{C.R}")

    for res in results:
        ed    = res["edition"]
        st    = stats_map[ed]
        label = T["java_ed"] if ed=="java" else T["bed_ed"]
        ec    = C.CYN if ed=="java" else C.MAG
        icon  = "☕" if ed=="java" else "📱"

        print(SEP)
        print(f"  {ec}{C.BD}{icon}  {label}{C.R}  {C.DIM}│{C.R}  {C.WHT}{host}{C.R}")
        print(THIN)

        if not res["ok"]:
            err = (res.get("error") or "bilinmiyor")[:55]
            att = res.get("attempts",1)
            print(f"  {C.RED}{C.BD} ✖  {T['status']:<12}{C.R}│  ❌ {T['offline']}")
            print(f"  {C.RED}    {T['error']:<12}{C.R}│  {err}")
            print(f"  {C.DIM}    {T['conn_attempts']:<12}{C.R}│  {att}x {C.RED}başarısız{C.R}")
        else:
            p    = res.get("ping") or 0
            pc   = C.GRN if p<80 else C.YLW if p<200 else C.RED
            pl   = res.get("players",0)
            mx   = res.get("max_players",1)
            oc   = C.GRN if pl<mx else C.YLW if pl==mx else C.RED
            att  = res.get("attempts",1)
            avg,mn,mxp = st.ping_stats()
            loss = st.pkt_loss()
            lc   = C.GRN if loss<3 else C.YLW if loss<10 else C.RED
            t_key= st.trend()
            t_lbl= T["rising"] if t_key=="up" else T["falling"] if t_key=="down" else T["stable"]
            t_col= C.GRN if t_key=="up" else C.RED if t_key=="down" else C.YLW
            scr  = st.score()
            sc   = C.GRN if scr>=75 else C.YLW if scr>=40 else C.RED

            # Oyuncu bar
            bar_len = 20
            filled  = round(pl/mx*bar_len) if mx>0 else 0
            bar = f"{oc}{'█'*filled}{C.DIM}{'░'*(bar_len-filled)}{C.R}"

            rows = [
                (f" ✔  {T['status']}",    f"✅ {T['online']}   {C.DIM}({T['conn_attempts']}: {att}x){C.R}"),
                (f" ⚡  {T['ping']}",      f"{pc}{p} ms{C.R}   {C.DIM}{T['avg_ping']}:{avg}  {T['min_ping']}:{mn}  {T['max_ping']}:{mxp}{C.R}"),
                (f" 👥  {T['players']}",   f"{oc}{pl}{C.R}/{mx}  {bar}"),
                (f" 📈  {T['trend']}",     f"{t_col}{t_lbl}{C.R}   {C.DIM}Ort:{st.avg_players()} | Tepe:{st.peak}{C.R}"),
                (f" 📦  {T['version']}",   f"{res.get('version','?')}  {C.DIM}[{T['proto']}:{res.get('protocol','?')}]{C.R}"),
                (f" 📝  {T['motd']}",      f"{res.get('motd','—') or '—'}"),
                (f" 📡  {T['pkt_loss']}",  f"{lc}{loss}%{C.R}"),
                (f" 🕐  {T['uptime']}",    st.uptime()),
                (f" 📊  {T['srv_score']}", f"{sc}{scr}/100{C.R}"),
                (f" ✅  {T['response_ok']}",f"{C.GRN}{st.ok}{C.R}/{st.total}  {C.DIM}({T['total_checks']}){C.R}"),
            ]
            if ed == "java":
                rows.append((f" 🖼   Favicon", "✅ Var" if res.get("favicon") else "❌ Yok"))
            if ed == "bedrock":
                rows.append((f" 🎮  {T['gamemode']}", str(res.get("gamemode","?"))))
                rows.append((f" 🗺   {T['map_name']}",  str(res.get("map_name","?"))))

            for lbl, val in rows:
                print(f"  {C.WHT}{lbl:<22}{C.DIM}│{C.R} {val}")

            g = st.graph()
            if g:
                print(THIN)
                cnt = len(st.history)
                print(f"  {C.DIM}{T['graph']} (n={cnt}):{C.R}")
                print(f"  {g}")

            sample = res.get("sample",[])
            if sample:
                print(THIN)
                print(f"  {C.YLW}{C.BD} 👤 {T['visible']}:{C.R}")
                for nm in sample[:12]:
                    print(f"      {C.WHT}• {nm}{C.R}")

    print(SEP)
    ts_now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"  {C.DIM}🕒 {ts_now}   {T['cycle']} #{cycle}   {spin_char()}{C.R}")
    # LOG 1 — adem1545_*.log (panel adı)
    if log1_yolu and not str(log1_yolu).startswith("("):
        k1 = f"...{log1_yolu[-46:]}" if len(log1_yolu)>46 else log1_yolu
        print(f"  {C.GLD}📋 Panel Logu : {C.GRN}{k1}{C.R}")
    else:
        print(f"  {C.RED}📋 Panel Logu : {log1_yolu or 'yok'}{C.R}")
    # LOG 2 — sunucu_ip_*.json (sunucu adı)
    if log2_yolu and not str(log2_yolu).startswith("("):
        k2 = f"...{log2_yolu[-46:]}" if len(log2_yolu)>46 else log2_yolu
        print(f"  {C.GLD}📄 Sunucu JSON: {C.GRN}{k2}{C.R}")
    else:
        print(f"  {C.RED}📄 Sunucu JSON: {log2_yolu or 'yok'}{C.R}")
    print(SEP)
    print(f"\n  {C.YLW}{T['quit']}{C.R}   {C.DIM}{T['refresh']}{C.R}\n")

# ──────────────────────────────────────────────────────────────
#  GİRİŞ YARDIMCISI
# ──────────────────────────────────────────────────────────────
def ask(prompt, valid=None, default=None):
    while True:
        print(f"  {C.CYN}{prompt}{C.R}", end="", flush=True)
        try:
            v = sys.stdin.readline().rstrip("\n").strip()
        except (EOFError, KeyboardInterrupt):
            sys.exit(0)
        if not v and default is not None:
            return default
        if valid is None or v in valid:
            return v
        print(f"  {C.RED}Geçersiz, tekrar dene.{C.R}")

# ──────────────────────────────────────────────────────────────
#  ANA
# ──────────────────────────────────────────────────────────────
# ──────────────────────────────────────────────────────────────
#  INFO EKRANI
# ──────────────────────────────────────────────────────────────
INFO_METINLER = {
    "TR": [
        ("Araç"      , "Minecraft Analyzer v4.0"),
        ("Tasarımcı" , "adem1545"),
        ("Sürümler"  , "Java Edition (PC)  &  Bedrock / PE (Mobil)"),
        ("Diller"    , "Türkçe  |  English  |  Deutsch"),
        ("Protokoller", "TCP (Java SLP)  &  UDP RakNet (Bedrock)"),
        ("Analiz"    , "Ping, Oyuncu, Trend, Skor, Paket Kaybı, Grafik"),
        ("Log Türleri", "Panel Logu (.log)  +  Sunucu JSON (.json)"),
        ("Kayıt Yeri" , "~/adem1545/kayitlar/"),
        ("Çıkış"     , "Analiz ekranında  q + Enter"),
    ],
    "EN": [
        ("Tool"      , "Minecraft Analyzer v4.0"),
        ("Designer"  , "adem1545"),
        ("Editions"  , "Java Edition (PC)  &  Bedrock / PE (Mobile)"),
        ("Languages" , "Turkish  |  English  |  German"),
        ("Protocols" , "TCP (Java SLP)  &  UDP RakNet (Bedrock)"),
        ("Analysis"  , "Ping, Players, Trend, Score, Packet Loss, Graph"),
        ("Log Types" , "Panel Log (.log)  +  Server JSON (.json)"),
        ("Save Path" , "~/adem1545/kayitlar/"),
        ("Exit"      , "Press  q + Enter  in analysis screen"),
    ],
    "DE": [
        ("Tool"       , "Minecraft Analyzer v4.0"),
        ("Designer"   , "adem1545"),
        ("Editionen"  , "Java Edition (PC)  &  Bedrock / PE (Mobil)"),
        ("Sprachen"   , "Türkisch  |  Englisch  |  Deutsch"),
        ("Protokolle" , "TCP (Java SLP)  &  UDP RakNet (Bedrock)"),
        ("Analyse"    , "Ping, Spieler, Trend, Score, Paketverlust, Grafik"),
        ("Log-Typen"  , "Panel-Log (.log)  +  Server-JSON (.json)"),
        ("Speicherpfad", "~/adem1545/kayitlar/"),
        ("Beenden"    , "q + Enter  im Analyse-Bildschirm"),
    ],
}

def info_ekrani(dil_kodu):
    clr(); static_logo()
    satirlar  = INFO_METINLER.get(dil_kodu, INFO_METINLER["TR"])
    basliklar = {"TR":"─── Hakkında ───","EN":"─── About ───","DE":"─── Über ───"}
    baslik    = basliklar.get(dil_kodu, "─── Info ───")
    print("")
    print(f"  {C.GLD}{C.BD}{baslik}{C.R}")
    print("")
    for anahtar, deger in satirlar:
        print(f"  {C.CYN}{anahtar:<14}{C.R}│  {C.WHT}{deger}{C.R}")
    print("")
    print(f"  {C.DIM}{'─'*55}{C.R}")
    devam_m = {
        "TR": "Devam etmek için Enter'a bas...",
        "EN": "Press Enter to continue...",
        "DE": "Enter drücken zum Fortfahren...",
    }
    print(f"  {C.YLW}{devam_m.get(dil_kodu, 'Enter...')}{C.R}")
    try: sys.stdin.readline()
    except: pass


# ──────────────────────────────────────────────────────────────
#  ANA MENÜ
# ──────────────────────────────────────────────────────────────
def ana_menu(dil_kodu="TR"):
    T = LANG[dil_kodu]

    MM = {
        "TR": {
            "baslik"  : "⛏  ANA MENÜ",
            "tara"    : "[1] 🎯  Sunucuyu Tara",
            "dil"     : "[2] 🌐  Dil Değiştir",
            "info"    : "[3] ℹ   Hakkında",
            "cikis"   : "[4] ✖   Çıkış",
            "sor"     : "Seçiminiz: ",
            "bitti"   : "Analiz tamamlandı. Ne yapmak istersiniz?",
            "ip_bos"  : "IP boş bırakılamaz!",
            "hosca"   : "Görüşmek üzere! 👋",
            "dil_deg" : "Dil Değiştir",
        },
        "EN": {
            "baslik"  : "⛏  MAIN MENU",
            "tara"    : "[1] 🎯  Scan Server",
            "dil"     : "[2] 🌐  Change Language",
            "info"    : "[3] ℹ   About",
            "cikis"   : "[4] ✖   Exit",
            "sor"     : "Your choice: ",
            "bitti"   : "Analysis complete. What would you like to do?",
            "ip_bos"  : "IP cannot be empty!",
            "hosca"   : "Goodbye! 👋",
            "dil_deg" : "Change Language",
        },
        "DE": {
            "baslik"  : "⛏  HAUPTMENÜ",
            "tara"    : "[1] 🎯  Server scannen",
            "dil"     : "[2] 🌐  Sprache ändern",
            "info"    : "[3] ℹ   Über",
            "cikis"   : "[4] ✖   Beenden",
            "sor"     : "Ihre Wahl: ",
            "bitti"   : "Analyse fertig. Was möchten Sie tun?",
            "ip_bos"  : "IP darf nicht leer sein!",
            "hosca"   : "Auf Wiedersehen! 👋",
            "dil_deg" : "Sprache ändern",
        },
    }

    while True:
        m = MM[dil_kodu]
        T = LANG[dil_kodu]
        clr(); static_logo()
        print(f"  {C.GLD}{C.BD}║  {m['baslik']:<40}║{C.R}")
        print(f"  {C.GLD}{C.BD}╠{'═'*42}╣{C.R}")
        print(f"  {C.GLD}║  {C.GRN}{C.BD}{m['tara']:<40}{C.GLD}║{C.R}")
        print(f"  {C.GLD}║  {C.CYN}{m['dil']:<40}{C.GLD}║{C.R}")
        print(f"  {C.GLD}║  {C.YLW}{m['info']:<40}{C.GLD}║{C.R}")
        print(f"  {C.GLD}║  {C.RED}{m['cikis']:<40}{C.GLD}║{C.R}")
        print(f"  {C.GLD}{C.BD}╚{'═'*42}╝{C.R}")
        print()
        secim = ask(f"  {m['sor']}", ["1","2","3","4"], "1")

        # ── [4] Çıkış ─────────────────────────────────────────────────────
        if secim == "4":
            clr(); static_logo()
            break

        # ── [2] Dil değiştir ──────────────────────────────────────────────
        if secim == "2":
            clr(); static_logo()
            T0 = LANG["TR"]
            for secenek in T0["lang_opts"]: print(f"  {C.WHT}{secenek}{C.R}")
            yeni_dil = ask("→ ", ["1","2","3"], "1")
            dil_kodu = {"1":"TR","2":"EN","3":"DE"}[yeni_dil]
            continue

        # ── [3] Hakkında ──────────────────────────────────────────────────
        if secim == "3":
            info_ekrani(dil_kodu)
            continue

        # ── [1] Sunucuyu Tara ─────────────────────────────────────────────
        clr(); static_logo()
        for secenek in T["ed_opts"]: print(f"  {C.WHT}{secenek}{C.R}")
        ec          = ask("→ ", ["1","2","3"], "1")
        kullan_java = ec in ("1","3")
        kullan_bed  = ec in ("2","3")
        iki_mod     = ec == "3"

        clr(); static_logo()
        print()
        sunucu_ip = ask(T["enter_ip"])
        if not sunucu_ip:
            print(f"  {C.RED}{m['ip_bos']}{C.R}")
            time.sleep(1.5)
            continue

        # Java → port sorma, sabit 25565
        # Bedrock → port sor
        java_port    = 25565
        bedrock_port = 19132
        if kullan_bed:
            gb = ask(T["port_b"], default="")
            if gb.isdigit(): bedrock_port = int(gb)

        istatistik = {}
        if kullan_java: istatistik["java"]    = Stats()
        if kullan_bed:  istatistik["bedrock"] = Stats()

        dur = threading.Event()

        def bekci():
            while not dur.is_set():
                try:
                    satir = sys.stdin.readline()
                    if satir.strip().lower() == "q":
                        dur.set()
                except:
                    dur.set()

        threading.Thread(target=bekci, daemon=True).start()

        dongu  = 0
        log1_p = None
        log2_p = None

        while not dur.is_set():
            dongu += 1
            sonuclar  = []
            kayit_lst = []

            if kullan_java:
                sonuc = query_java(sunucu_ip, java_port)
                istatistik["java"].record(sonuc)
                sonuclar.append(sonuc)
                kayit_lst.append({**sonuc, "port": java_port})

            if kullan_bed:
                sonuc = query_bedrock(sunucu_ip, bedrock_port)
                istatistik["bedrock"].record(sonuc)
                sonuclar.append(sonuc)
                kayit_lst.append({**sonuc, "port": bedrock_port})

            log1_p, log2_p = save_record(kayit_lst, sunucu_ip, java_port, bedrock_port, dongu)
            draw_panel(sonuclar, istatistik, T, dongu, log1_p, log2_p, sunucu_ip, iki_mod)

            for _ in range(100):
                if dur.is_set(): break
                time.sleep(0.1)

        # Analiz bitti → ana menüye dön (döngü başına)
        clr(); static_logo()
        if log1_p and not str(log1_p).startswith("("):
            print(f"  {C.DIM}📋 {log1_p}{C.R}")
        if log2_p and not str(log2_p).startswith("("):
            print(f"  {C.DIM}📄 {log2_p}{C.R}")
        time.sleep(2)


def main():
    animated_logo(frames=18)
    time.sleep(0.2)
    clr()
    static_logo()

    # Dil seç (bir kez, program boyunca sabit)
    T0 = LANG["TR"]
    print(f"\n  {C.YLW}{C.BD}{T0['sel_lang']}{C.R}")
    for secenek in T0["lang_opts"]: print(f"  {C.WHT}{secenek}{C.R}")
    dil_sec = ask("→ ", ["1","2","3"], "1")
    dil     = {"1":"TR","2":"EN","3":"DE"}[dil_sec]

    ana_menu(dil)

if __name__ == "__main__":
    main()
