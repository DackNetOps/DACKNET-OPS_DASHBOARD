#!/usr/bin/env python3
"""
DackNet-Ops  —  Graphical Hacker Dashboard
Operative: Owen | dacknet4631@gmail.com
HACK • DEFEND • DOMINATE
"""

import sys, os, socket, platform, threading, time, json, re, subprocess
import urllib.request, urllib.parse, urllib.error
from datetime import datetime
import psutil

from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout, QHBoxLayout,
    QTextEdit, QPushButton, QLineEdit, QStackedWidget, QScrollArea,
    QFrame, QGridLayout, QSizePolicy, QSpacerItem, QGraphicsDropShadowEffect,
    QProgressBar, QTableWidget, QTableWidgetItem, QHeaderView,
    QDialog, QDialogButtonBox
)
from PyQt5.QtCore import (
    Qt, QTimer, QThread, pyqtSignal, QPropertyAnimation,
    QEasingCurve, QSize, QRect, QPoint, QPointF
)
from PyQt5.QtGui import (
    QFont, QColor, QPalette, QPixmap, QIcon, QPainter, QPen,
    QBrush, QLinearGradient, QRadialGradient, QFontDatabase,
    QPolygonF, QConicalGradient, QPainterPath
)
import math, random

# ── CONSTANTS ─────────────────────────────────────────────────────────────────
PASSWORD      = "dacknet@4631"
COMPANY       = "DackNet-Ops"
EMAIL         = "dacknet4631@gmail.com"
OPERATOR      = "Owen"
WEBSITE       = "https://dacknetops.github.io/DackNet-Ops_Official_Website/"
GITHUB        = "https://github.com/dacknetops"
TAGLINE       = "HACK  •  DEFEND  •  DOMINATE"
MISSION       = ("Providing cutting-edge protection to digital data through "
                 "intelligence-driven and ethical cyber defense operations.")
LOGO_PATH     = os.path.join(os.path.dirname(__file__), "dacknet_logo.png")

# Brand colors
C_BLACK   = "#000000"
C_BG      = "#080808"
C_PANEL   = "#0d1100"
C_GREEN   = "#39FF14"
C_DGREEN  = "#1a7a05"
C_MGREEN  = "#22cc00"
C_WHITE   = "#e8ffe8"
C_DIM     = "#4a7a4a"
C_RED     = "#ff3333"
C_ORANGE  = "#ff8800"
C_YELLOW  = "#ffee00"
C_BORDER  = "#1e3a0e"

VULN_POOL = [
    ("LOW",      "Outdated SSL/TLS version on loopback interface"),
    ("MEDIUM",   "Suspicious outbound DNS to unknown resolver"),
    ("HIGH",     "Port scan activity detected from external host"),
    ("CRITICAL", "Brute-force attempt on SSH service (port 22)"),
    ("LOW",      "Unencrypted HTTP traffic observed on eth0"),
    ("MEDIUM",   "ARP spoofing pattern on local network segment"),
    ("HIGH",     "Unexpected privilege escalation attempt"),
    ("LOW",      "Weak cipher suite negotiated on TLS handshake"),
    ("MEDIUM",   "ICMP flood detected — possible DDoS probe"),
    ("CRITICAL", "Reverse shell connection attempt blocked"),
    ("LOW",      "mDNS broadcast leak — device fingerprint exposed"),
    ("HIGH",     "Unauthorized root login attempt via console"),
]

LEVEL_COLOR = {
    "LOW":      C_YELLOW,
    "MEDIUM":   C_ORANGE,
    "HIGH":     C_RED,
    "CRITICAL": "#ff00ff",
}

# ── FONTS ─────────────────────────────────────────────────────────────────────
def mono(size=11, bold=False):
    f = QFont("Courier New", size)
    f.setBold(bold)
    return f

def title_font(size=18):
    f = QFont("Courier New", size, QFont.Bold)
    return f

# ── HELPERS ───────────────────────────────────────────────────────────────────
def ts():
    return datetime.now().strftime("%H:%M:%S")

def dts():
    return datetime.now().strftime("%Y-%m-%d  %H:%M:%S")

def glow_effect(widget, color=C_GREEN, radius=18):
    eff = QGraphicsDropShadowEffect()
    eff.setBlurRadius(radius)
    eff.setColor(QColor(color))
    eff.setOffset(0, 0)
    widget.setGraphicsEffect(eff)
    return eff

# ── STYLED WIDGETS ─────────────────────────────────────────────────────────────

def green_btn(text, min_w=140, h=36):
    b = QPushButton(text)
    b.setMinimumSize(min_w, h)
    b.setFont(mono(10, True))
    b.setStyleSheet(f"""
        QPushButton {{
            background: transparent;
            color: {C_GREEN};
            border: 1px solid {C_MGREEN};
            border-radius: 4px;
            padding: 4px 14px;
            letter-spacing: 1px;
        }}
        QPushButton:hover {{
            background: {C_DGREEN};
            color: #ffffff;
            border: 1px solid {C_GREEN};
        }}
        QPushButton:pressed {{
            background: {C_GREEN};
            color: {C_BLACK};
        }}
    """)
    glow_effect(b, C_GREEN, 10)
    return b

def section_frame():
    f = QFrame()
    f.setStyleSheet(f"""
        QFrame {{
            background: {C_PANEL};
            border: 1px solid {C_BORDER};
            border-radius: 6px;
        }}
    """)
    return f

def h_line():
    l = QFrame()
    l.setFrameShape(QFrame.HLine)
    l.setStyleSheet(f"color: {C_BORDER};")
    return l

def styled_table(cols):
    t = QTableWidget()
    t.setColumnCount(len(cols))
    t.setHorizontalHeaderLabels(cols)
    t.setStyleSheet(f"""
        QTableWidget {{
            background: {C_BG};
            color: {C_WHITE};
            border: 1px solid {C_BORDER};
            gridline-color: {C_BORDER};
            font-family: 'Courier New';
            font-size: 11px;
        }}
        QTableWidget::item {{ padding: 4px 8px; border: none; }}
        QTableWidget::item:selected {{ background: {C_DGREEN}; color: #fff; }}
        QHeaderView::section {{
            background: {C_PANEL};
            color: {C_GREEN};
            border: 1px solid {C_BORDER};
            font-family: 'Courier New';
            font-size: 11px;
            font-weight: bold;
            padding: 4px 8px;
        }}
        QScrollBar:vertical {{
            background: {C_BG};
            width: 8px;
            border: none;
        }}
        QScrollBar::handle:vertical {{
            background: {C_DGREEN};
            border-radius: 4px;
        }}
    """)
    t.horizontalHeader().setStretchLastSection(True)
    t.verticalHeader().setVisible(False)
    t.setEditTriggers(QTableWidget.NoEditTriggers)
    t.setSelectionBehavior(QTableWidget.SelectRows)
    t.setAlternatingRowColors(True)
    t.setStyleSheet(t.styleSheet() + f"alternate-background-color: #080f00;")
    return t

def styled_input(placeholder=""):
    e = QLineEdit()
    e.setPlaceholderText(placeholder)
    e.setFont(mono(11))
    e.setStyleSheet(f"""
        QLineEdit {{
            background: #050f00;
            color: {C_GREEN};
            border: 1px solid {C_BORDER};
            border-radius: 4px;
            padding: 6px 10px;
        }}
        QLineEdit:focus {{
            border: 1px solid {C_GREEN};
        }}
    """)
    return e

def label(text, color=C_WHITE, size=11, bold=False):
    l = QLabel(text)
    l.setFont(mono(size, bold))
    l.setStyleSheet(f"color: {color}; background: transparent;")
    return l

def green_label(text, size=11, bold=True):
    return label(text, C_GREEN, size, bold)

# ── RADAR WIDGET ──────────────────────────────────────────────────────────────
class RadarWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(280, 280)
        self.angle = 0
        self.blips = []
        self._timer = QTimer(self)
        self._timer.timeout.connect(self._tick)
        self._timer.start(30)
        self._spawn_blips()

    def _spawn_blips(self):
        self.blips = []
        for _ in range(random.randint(4, 8)):
            r   = random.uniform(0.15, 0.92)
            a   = random.uniform(0, 360)
            age = random.uniform(0, 1)
            self.blips.append([r, a, age])

    def _tick(self):
        self.angle = (self.angle + 1.5) % 360
        for b in self.blips:
            b[2] += 0.005
        self.blips = [b for b in self.blips if b[2] < 1.0]
        if len(self.blips) < 4 or random.random() < 0.008:
            a = self.angle
            r = random.uniform(0.1, 0.9)
            self.blips.append([r, a, 0])
        self.update()

    def paintEvent(self, ev):
        p = QPainter(self)
        p.setRenderHint(QPainter.Antialiasing)
        cx = self.width()  // 2
        cy = self.height() // 2
        R  = min(cx, cy) - 8

        # Background
        p.fillRect(self.rect(), QColor(C_BG))

        # Concentric rings
        pen = QPen(QColor(C_BORDER), 1)
        p.setPen(pen)
        for frac in [0.25, 0.5, 0.75, 1.0]:
            r = int(R * frac)
            p.drawEllipse(QPoint(cx, cy), r, r)

        # Crosshairs
        p.setPen(QPen(QColor(C_BORDER), 1))
        p.drawLine(cx - R, cy, cx + R, cy)
        p.drawLine(cx, cy - R, cx, cy + R)

        # Sweep gradient
        sweep_angle = 60
        for i in range(sweep_angle, 0, -1):
            a_deg = (self.angle - i) % 360
            alpha = int(180 * (1 - i / sweep_angle))
            col = QColor(C_GREEN)
            col.setAlpha(alpha)
            p.setPen(QPen(col, 1.5))
            rad = math.radians(-a_deg)
            x2 = cx + int(R * math.cos(rad))
            y2 = cy + int(R * math.sin(rad))
            p.drawLine(cx, cy, x2, y2)

        # Sweep leading line
        rad = math.radians(-self.angle)
        p.setPen(QPen(QColor(C_GREEN), 2))
        p.drawLine(cx, cy,
                   cx + int(R * math.cos(rad)),
                   cy + int(R * math.sin(rad)))

        # Blips
        for b in self.blips:
            r_px = b[0] * R
            a_rad = math.radians(-b[1])
            bx = cx + int(r_px * math.cos(a_rad))
            by = cy + int(r_px * math.sin(a_rad))
            fade = max(0, 1 - b[2])
            col = QColor(C_GREEN)
            col.setAlpha(int(255 * fade))
            p.setPen(Qt.NoPen)
            p.setBrush(QBrush(col))
            r2 = max(2, int(6 * fade))
            p.drawEllipse(QPoint(bx, by), r2, r2)
            # halo
            halo = QColor(C_GREEN)
            halo.setAlpha(int(60 * fade))
            p.setBrush(Qt.NoBrush)
            p.setPen(QPen(halo, 1))
            p.drawEllipse(QPoint(bx, by), r2 + 4, r2 + 4)

        # Center dot
        p.setPen(Qt.NoPen)
        p.setBrush(QBrush(QColor(C_GREEN)))
        p.drawEllipse(QPoint(cx, cy), 4, 4)

        # Label
        p.setPen(QPen(QColor(C_GREEN), 1))
        p.setFont(mono(8))
        p.drawText(QRect(0, self.height()-20, self.width(), 20),
                   Qt.AlignCenter, "⊙ NETWORK RADAR SCAN")

# ── BACKGROUND WORKERS ────────────────────────────────────────────────────────
class AlertWorker(QThread):
    new_alert = pyqtSignal(str, str, str)   # time, level, msg

    def run(self):
        idx = 0
        while True:
            time.sleep(2)
            level, msg = VULN_POOL[idx % len(VULN_POOL)]
            self.new_alert.emit(dts(), level, msg)
            idx += 1

class SysWorker(QThread):
    updated = pyqtSignal(dict)

    def run(self):
        while True:
            try:
                cpu  = psutil.cpu_percent(interval=1)
                ram  = psutil.virtual_memory()
                disk = psutil.disk_usage("/")
                net  = psutil.net_io_counters()
                self.updated.emit({
                    "cpu":  cpu,
                    "ram":  ram.percent,
                    "disk": disk.percent,
                    "net_sent": net.bytes_sent,
                    "net_recv": net.bytes_recv,
                })
            except Exception:
                pass
            time.sleep(2)

class LinkScanWorker(QThread):
    result = pyqtSignal(dict)

    def __init__(self, url):
        super().__init__()
        self.url = url

    def run(self):
        self.result.emit(scan_link(self.url))

class GithubWorker(QThread):
    result = pyqtSignal(list)

    def run(self):
        try:
            req = urllib.request.Request(
                "https://api.github.com/users/dacknetops/repos",
                headers={"User-Agent": "DackNetOps/1.0",
                         "Accept": "application/vnd.github.v3+json"}
            )
            with urllib.request.urlopen(req, timeout=8) as r:
                data = json.loads(r.read().decode())
            repos = []
            for r in data:
                repos.append({
                    "name": r.get("name","—"),
                    "desc": (r.get("description") or "No description")[:60],
                    "lang": r.get("language") or "—",
                    "stars": str(r.get("stargazers_count", 0)),
                    "url":  r.get("html_url","—"),
                    "updated": (r.get("updated_at") or "")[:10],
                })
            self.result.emit(repos)
        except Exception as e:
            self.result.emit([{"name": f"Error: {e}", "desc":"","lang":"","stars":"","url":"","updated":""}])

class WebsiteWorker(QThread):
    result = pyqtSignal(dict)

    def run(self):
        try:
            req = urllib.request.Request(WEBSITE,
                headers={"User-Agent": "DackNetOps-Monitor/1.0"})
            with urllib.request.urlopen(req, timeout=8) as r:
                code = r.getcode()
                size = len(r.read())
            self.result.emit({"ok": True, "code": code, "size": size})
        except Exception as e:
            self.result.emit({"ok": False, "error": str(e)})

# ── LINK SCANNER LOGIC ────────────────────────────────────────────────────────
SUSPICIOUS_RE = [
    r"bit\.ly", r"tinyurl", r"t\.co", r"goo\.gl",
    r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}",
    r"\.ru$", r"\.tk$", r"\.xyz$", r"\.top$",
    r"login.*paypal", r"verify.*account",
    r"free.*iphone", r"click.*here",
    r"\.php\?id=", r"eval\(", r"base64",
]
TRUSTED = ["google.com","github.com","microsoft.com","apple.com",
           "amazon.com","cloudflare.com","wikipedia.org","youtube.com"]

def scan_link(url):
    res = {"url": url, "verdict": "UNKNOWN", "score": 100,
           "flags": [], "https": False, "domain": "", "reachable": False, "redirect": None}
    try:
        parsed     = urllib.parse.urlparse(url if "://" in url else "http://"+url)
        res["domain"] = parsed.netloc.lower().lstrip("www.")
        res["https"]  = parsed.scheme == "https"
    except Exception:
        res["flags"].append("Could not parse URL")
        res["verdict"] = "SUSPICIOUS"
        return res

    if not res["https"]:
        res["score"] -= 20
        res["flags"].append("No HTTPS — connection is unencrypted")

    for td in TRUSTED:
        if res["domain"].endswith(td):
            res["score"] = min(res["score"] + 10, 100)
            res["flags"].append(f"✔ Matches trusted domain: {td}")

    for pat in SUSPICIOUS_RE:
        if re.search(pat, url, re.I):
            res["score"] -= 25
            res["flags"].append(f"⚠ Suspicious pattern: {pat}")

    try:
        req = urllib.request.Request(url, headers={"User-Agent": "DackNetOps-Scanner/1.0"})
        with urllib.request.urlopen(req, timeout=6) as r:
            res["reachable"] = True
            final = r.geturl()
            if final != url:
                res["redirect"] = final
                res["score"] -= 10
                res["flags"].append(f"⟳ Redirects to: {final}")
            res["flags"].append(f"HTTP {r.getcode()}")
    except urllib.error.HTTPError as e:
        res["flags"].append(f"HTTP Error {e.code}")
        res["score"] -= 10
    except Exception as e:
        res["flags"].append(f"Unreachable: {str(e)[:70]}")
        res["score"] -= 15

    score = max(0, res["score"])
    res["score"] = score
    res["verdict"] = "LEGITIMATE" if score >= 70 else ("SUSPICIOUS" if score >= 40 else "MALICIOUS")
    return res

# ══════════════════════════════════════════════════════════════════════════════
#  PASSWORD DIALOG
# ══════════════════════════════════════════════════════════════════════════════
class LoginDialog(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DackNet-Ops — Secure Access")
        self.setFixedSize(500, 380)
        self.setStyleSheet(f"background: {C_BG}; color: {C_WHITE};")
        self.attempts = 0
        self._build()

    def _build(self):
        lay = QVBoxLayout(self)
        lay.setSpacing(16)
        lay.setContentsMargins(40, 30, 40, 30)

        # Logo
        if os.path.exists(LOGO_PATH):
            lbl = QLabel()
            px  = QPixmap(LOGO_PATH).scaled(120, 120, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            lbl.setPixmap(px)
            lbl.setAlignment(Qt.AlignCenter)
            lay.addWidget(lbl)
        else:
            lay.addWidget(green_label("DackNet-Ops", 26, True))

        lay.addWidget(label(TAGLINE, C_DIM, 10))
        t = label(TAGLINE, C_DIM, 9)
        t.setAlignment(Qt.AlignCenter)
        lay.addWidget(t)

        lay.addWidget(h_line())
        lay.addWidget(green_label("◈  SECURE ACCESS TERMINAL", 12, True))
        lay.addWidget(label("Enter operative password to continue:", C_DIM, 10))

        self.pw_input = styled_input("Password")
        self.pw_input.setEchoMode(QLineEdit.Password)
        self.pw_input.returnPressed.connect(self._try_login)
        lay.addWidget(self.pw_input)

        self.msg = label("", C_RED, 10)
        self.msg.setAlignment(Qt.AlignCenter)
        lay.addWidget(self.msg)

        btn = green_btn("▶  AUTHENTICATE", 200, 40)
        btn.clicked.connect(self._try_login)
        lay.addWidget(btn, alignment=Qt.AlignCenter)

        footer = label(f"Operative: {OPERATOR}  |  {EMAIL}", C_DIM, 9)
        footer.setAlignment(Qt.AlignCenter)
        lay.addWidget(footer)

    def _try_login(self):
        if self.pw_input.text() == PASSWORD:
            self.accept()
        else:
            self.attempts += 1
            remaining = 3 - self.attempts
            if remaining <= 0:
                self.msg.setText("✘  ACCESS DENIED — Too many attempts.")
                QTimer.singleShot(1500, self.reject)
            else:
                self.msg.setText(f"✘  Wrong password. {remaining} attempt(s) left.")
            self.pw_input.clear()

# ══════════════════════════════════════════════════════════════════════════════
#  SIDEBAR NAV BUTTON
# ══════════════════════════════════════════════════════════════════════════════
class NavBtn(QPushButton):
    def __init__(self, icon_txt, label_txt, parent=None):
        super().__init__(parent)
        self.setText(f"  {icon_txt}  {label_txt}")
        self.setFont(mono(10, True))
        self.setCheckable(True)
        self.setMinimumHeight(44)
        self.setStyleSheet(f"""
            QPushButton {{
                background: transparent;
                color: {C_DIM};
                border: none;
                border-left: 3px solid transparent;
                text-align: left;
                padding-left: 12px;
            }}
            QPushButton:hover {{
                background: {C_PANEL};
                color: {C_MGREEN};
                border-left: 3px solid {C_MGREEN};
            }}
            QPushButton:checked {{
                background: {C_PANEL};
                color: {C_GREEN};
                border-left: 3px solid {C_GREEN};
            }}
        """)

# ══════════════════════════════════════════════════════════════════════════════
#  STAT CARD
# ══════════════════════════════════════════════════════════════════════════════
class StatCard(QFrame):
    def __init__(self, title, value="—", unit="", color=C_GREEN):
        super().__init__()
        self.color = color
        self.setStyleSheet(f"""
            QFrame {{
                background: {C_PANEL};
                border: 1px solid {C_BORDER};
                border-radius: 8px;
            }}
        """)
        lay = QVBoxLayout(self)
        lay.setContentsMargins(16, 12, 16, 12)
        lay.setSpacing(4)

        self.title_lbl = label(title, C_DIM, 9)
        self.val_lbl   = label(value, color, 22, True)
        self.unit_lbl  = label(unit,  C_DIM, 9)

        lay.addWidget(self.title_lbl)
        lay.addWidget(self.val_lbl)
        lay.addWidget(self.unit_lbl)

        glow_effect(self, color, 8)

    def set_value(self, v, unit=""):
        self.val_lbl.setText(str(v))
        if unit:
            self.unit_lbl.setText(unit)

# ══════════════════════════════════════════════════════════════════════════════
#  PROGRESS BAR CARD
# ══════════════════════════════════════════════════════════════════════════════
class BarCard(QFrame):
    def __init__(self, title, color=C_GREEN):
        super().__init__()
        self.setStyleSheet(f"background: {C_PANEL}; border: 1px solid {C_BORDER}; border-radius: 8px;")
        lay = QVBoxLayout(self)
        lay.setContentsMargins(14, 10, 14, 10)
        lay.setSpacing(6)
        row = QHBoxLayout()
        self.tlbl = label(title, C_DIM, 9)
        self.vlbl = label("0%", color, 10, True)
        row.addWidget(self.tlbl)
        row.addStretch()
        row.addWidget(self.vlbl)
        lay.addLayout(row)
        self.bar = QProgressBar()
        self.bar.setRange(0, 100)
        self.bar.setTextVisible(False)
        self.bar.setFixedHeight(6)
        self.bar.setStyleSheet(f"""
            QProgressBar {{ background: {C_BG}; border-radius: 3px; border: none; }}
            QProgressBar::chunk {{ background: {color}; border-radius: 3px; }}
        """)
        lay.addWidget(self.bar)

    def set_value(self, v):
        self.bar.setValue(int(v))
        self.vlbl.setText(f"{v:.1f}%")

# ══════════════════════════════════════════════════════════════════════════════
#  PAGES
# ══════════════════════════════════════════════════════════════════════════════

# ── DASHBOARD PAGE ─────────────────────────────────────────────────────────────
class DashboardPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"background: {C_BG};")
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)

        root.addWidget(green_label("◈  SYSTEM INTELLIGENCE DASHBOARD", 14, True))
        root.addWidget(h_line())

        # Stat cards
        self.cpu_card  = StatCard("CPU USAGE",   "—", "%",    C_GREEN)
        self.ram_card  = StatCard("RAM USAGE",   "—", "%",    C_MGREEN)
        self.disk_card = StatCard("DISK USAGE",  "—", "%",    C_YELLOW)
        self.up_card   = StatCard("SYSTEM UPTIME","—","",      C_DIM)

        cards_row = QHBoxLayout()
        for c in [self.cpu_card, self.ram_card, self.disk_card, self.up_card]:
            cards_row.addWidget(c)
        root.addLayout(cards_row)

        # Bars row
        self.cpu_bar  = BarCard("CPU",  C_GREEN)
        self.ram_bar  = BarCard("RAM",  C_MGREEN)
        self.disk_bar = BarCard("DISK", C_YELLOW)
        bars_row = QHBoxLayout()
        for b in [self.cpu_bar, self.ram_bar, self.disk_bar]:
            bars_row.addWidget(b)
        root.addLayout(bars_row)

        # Middle — sys info table + radar side by side
        mid = QHBoxLayout()
        mid.setSpacing(16)

        # Left: system details table
        left = section_frame()
        ll = QVBoxLayout(left)
        ll.setContentsMargins(12, 12, 12, 12)
        ll.addWidget(green_label("HOST INFORMATION", 11, True))
        self.sys_tbl = styled_table(["KEY", "VALUE"])
        self.sys_tbl.setColumnWidth(0, 160)
        ll.addWidget(self.sys_tbl)
        mid.addWidget(left, 3)

        # Right: radar
        right = section_frame()
        rl = QVBoxLayout(right)
        rl.setContentsMargins(12, 12, 12, 12)
        rl.addWidget(green_label("NETWORK RADAR", 11, True))
        self.radar = RadarWidget()
        rl.addWidget(self.radar)
        mid.addWidget(right, 2)

        root.addLayout(mid)
        self._populate_sys_info()

    def _populate_sys_info(self):
        uname = platform.uname()
        boot  = datetime.fromtimestamp(psutil.boot_time())
        uptime = str(datetime.now() - boot).split(".")[0]
        ram   = psutil.virtual_memory()
        disk  = psutil.disk_usage("/")
        rows  = [
            ("Hostname",     socket.gethostname()),
            ("OS",           f"{uname.system} {uname.release}"),
            ("Architecture", uname.machine),
            ("Processor",    (uname.processor or "N/A")[:40]),
            ("CPU Cores",    str(psutil.cpu_count(logical=True))),
            ("RAM Total",    f"{ram.total // (1024**2):,} MB"),
            ("Disk Total",   f"{disk.total // (1024**3):,} GB"),
            ("Python",       platform.python_version()),
            ("Uptime",       uptime),
            ("Boot Time",    boot.strftime("%Y-%m-%d %H:%M")),
        ]
        self.sys_tbl.setRowCount(len(rows))
        for i, (k, v) in enumerate(rows):
            ki = QTableWidgetItem(k)
            vi = QTableWidgetItem(v)
            ki.setForeground(QColor(C_GREEN))
            vi.setForeground(QColor(C_WHITE))
            self.sys_tbl.setItem(i, 0, ki)
            self.sys_tbl.setItem(i, 1, vi)

        # cache uptime for live refresh
        self._boot = datetime.fromtimestamp(psutil.boot_time())

    def update_stats(self, data):
        self.cpu_card.set_value(f"{data['cpu']:.1f}")
        self.ram_card.set_value(f"{data['ram']:.1f}")
        self.disk_card.set_value(f"{data['disk']:.1f}")
        self.cpu_bar.set_value(data["cpu"])
        self.ram_bar.set_value(data["ram"])
        self.disk_bar.set_value(data["disk"])
        uptime = str(datetime.now() - self._boot).split(".")[0]
        self.up_card.set_value(uptime)

# ── NETWORK PAGE ──────────────────────────────────────────────────────────────
class NetworkPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"background: {C_BG};")
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)

        hdr = QHBoxLayout()
        hdr.addWidget(green_label("⌁  NETWORK INTERFACE MATRIX", 14, True))
        hdr.addStretch()
        refresh_btn = green_btn("⟳  REFRESH", 110)
        refresh_btn.clicked.connect(self._load)
        hdr.addWidget(refresh_btn)
        root.addLayout(hdr)
        root.addWidget(h_line())

        # Radar + table
        mid = QHBoxLayout()
        mid.setSpacing(16)

        radar_frame = section_frame()
        rl = QVBoxLayout(radar_frame)
        rl.setContentsMargins(12,12,12,12)
        rl.addWidget(green_label("RADAR SCAN", 11, True))
        self.radar = RadarWidget()
        self.radar.setMinimumSize(300, 300)
        rl.addWidget(self.radar)
        mid.addWidget(radar_frame, 1)

        right = QVBoxLayout()
        self.tbl = styled_table(["INTERFACE", "TYPE", "IPv4", "IPv6 (prefix)", "MAC", "STATUS", "SPEED"])
        right.addWidget(self.tbl)

        # Stats cards
        stats_row = QHBoxLayout()
        self.bytes_sent = StatCard("BYTES SENT", "—", "", C_MGREEN)
        self.bytes_recv = StatCard("BYTES RECV", "—", "", C_GREEN)
        stats_row.addWidget(self.bytes_sent)
        stats_row.addWidget(self.bytes_recv)
        right.addLayout(stats_row)

        mid.addLayout(right, 2)
        root.addLayout(mid)
        self._load()

    def _load(self):
        ifaces = []
        addrs  = psutil.net_if_addrs()
        stats  = psutil.net_if_stats()

        TYPE_MAP = {"lo": "LOOPBACK", "bt": "BLUETOOTH",
                    "wl": "WIFI", "wlan": "WIFI", "en": "ETHERNET", "eth": "ETHERNET"}

        for name, addr_list in addrs.items():
            st = stats.get(name)
            ipv4 = ipv6 = mac = "—"
            for a in addr_list:
                if a.family == socket.AF_INET:
                    ipv4 = a.address
                elif a.family == socket.AF_INET6:
                    ipv6 = a.address.split("%")[0][:28]
                elif str(a.family) in ("AddressFamily.AF_LINK", "-1", str(getattr(socket,"AF_PACKET",-1))):
                    mac  = a.address
            itype = "LOOPBACK" if "lo" in name.lower() else \
                    "BLUETOOTH" if any(x in name.lower() for x in ["bt","bluetooth"]) else \
                    "WIFI" if any(x in name.lower() for x in ["wl","wi"]) else "ETHERNET"
            is_up = st.isup if st else False
            speed = f"{st.speed}M" if st and st.speed else "—"
            ifaces.append((name, itype, ipv4, ipv6, mac, is_up, speed))

        self.tbl.setRowCount(len(ifaces))
        TYPE_ICON = {"LOOPBACK":"⟲","BLUETOOTH":"⚡","WIFI":"◈","ETHERNET":"⌁"}
        for i, (nm, tp, ip4, ip6, m, up, spd) in enumerate(ifaces):
            items = [
                (nm,  C_WHITE),
                (f"{TYPE_ICON.get(tp,'○')} {tp}", C_MGREEN),
                (ip4, C_WHITE),
                (ip6, C_DIM),
                (m,   C_DIM),
                ("● UP" if up else "○ DOWN", C_GREEN if up else C_RED),
                (spd, C_WHITE),
            ]
            for j,(txt,col) in enumerate(items):
                it = QTableWidgetItem(txt)
                it.setForeground(QColor(col))
                self.tbl.setItem(i, j, it)

        net = psutil.net_io_counters()
        def fmt(b):
            if b > 1e9: return f"{b/1e9:.2f} GB"
            if b > 1e6: return f"{b/1e6:.2f} MB"
            return f"{b/1e3:.1f} KB"
        self.bytes_sent.set_value(fmt(net.bytes_sent))
        self.bytes_recv.set_value(fmt(net.bytes_recv))

    def update_stats(self, data):
        net = psutil.net_io_counters()
        def fmt(b):
            if b > 1e9: return f"{b/1e9:.2f} GB"
            if b > 1e6: return f"{b/1e6:.2f} MB"
            return f"{b/1e3:.1f} KB"
        self.bytes_sent.set_value(fmt(net.bytes_sent))
        self.bytes_recv.set_value(fmt(net.bytes_recv))

# ── ALERTS PAGE ───────────────────────────────────────────────────────────────
class AlertsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"background: {C_BG};")
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)

        hdr = QHBoxLayout()
        hdr.addWidget(green_label("⚠  LIVE VULNERABILITY ALERTS", 14, True))
        hdr.addStretch()
        self.count_lbl = label("0 alerts", C_DIM, 10)
        hdr.addWidget(self.count_lbl)
        clr_btn = green_btn("✕  CLEAR", 100)
        clr_btn.clicked.connect(self._clear)
        hdr.addWidget(clr_btn)
        root.addLayout(hdr)
        root.addWidget(h_line())

        # Summary stat cards
        sr = QHBoxLayout()
        self.cards = {}
        for lvl in ["CRITICAL","HIGH","MEDIUM","LOW"]:
            c = StatCard(lvl, "0", "events", LEVEL_COLOR[lvl])
            self.cards[lvl] = c
            sr.addWidget(c)
        root.addLayout(sr)

        self.tbl = styled_table(["TIME", "LEVEL", "DESCRIPTION"])
        self.tbl.setColumnWidth(0, 180)
        self.tbl.setColumnWidth(1, 100)
        root.addWidget(self.tbl)

        self._counts = {l: 0 for l in LEVEL_COLOR}

    def add_alert(self, ts, level, msg):
        self._counts[level] = self._counts.get(level, 0) + 1
        self.cards[level].set_value(str(self._counts[level]))

        row = self.tbl.rowCount()
        self.tbl.insertRow(0)   # newest on top
        col = LEVEL_COLOR.get(level, C_WHITE)

        for j, txt in enumerate([ts, level, msg]):
            it = QTableWidgetItem(txt)
            it.setForeground(QColor(col if j == 1 else C_WHITE))
            if j == 1:
                it.setFont(mono(11, True))
            self.tbl.setItem(0, j, it)

        total = sum(self._counts.values())
        self.count_lbl.setText(f"{total} total alerts")

        # Keep max 200 rows
        while self.tbl.rowCount() > 200:
            self.tbl.removeRow(self.tbl.rowCount()-1)

    def _clear(self):
        self.tbl.setRowCount(0)
        self._counts = {l: 0 for l in LEVEL_COLOR}
        for c in self.cards.values():
            c.set_value("0")
        self.count_lbl.setText("0 alerts")

# ── LINK SCANNER PAGE ─────────────────────────────────────────────────────────
class LinkScanPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"background: {C_BG};")
        self._worker = None
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)

        root.addWidget(green_label("🔍  LINK INTELLIGENCE SCANNER", 14, True))
        root.addWidget(label(
            "Submit any URL for DackNet-Ops threat intelligence analysis.", C_DIM, 10))
        root.addWidget(h_line())

        # URL input row
        row = QHBoxLayout()
        self.url_input = styled_input("https://example.com  —  paste URL here")
        self.url_input.returnPressed.connect(self._scan)
        row.addWidget(self.url_input)
        self.scan_btn = green_btn("▶  SCAN", 120, 38)
        self.scan_btn.clicked.connect(self._scan)
        row.addWidget(self.scan_btn)
        root.addLayout(row)

        # Result panel
        self.result_frame = section_frame()
        rf = QVBoxLayout(self.result_frame)
        rf.setContentsMargins(20, 16, 20, 16)
        rf.setSpacing(10)

        self.verdict_lbl = green_label("  ◉  Awaiting scan...", 18, True)
        self.verdict_lbl.setAlignment(Qt.AlignCenter)
        rf.addWidget(self.verdict_lbl)

        stats_row = QHBoxLayout()
        self.score_card  = StatCard("TRUST SCORE", "—", "/ 100", C_GREEN)
        self.https_card  = StatCard("HTTPS",       "—", "",       C_MGREEN)
        self.reach_card  = StatCard("REACHABLE",   "—", "",       C_YELLOW)
        self.domain_card = StatCard("DOMAIN",      "—", "",       C_DIM)
        for c in [self.score_card, self.https_card, self.reach_card, self.domain_card]:
            stats_row.addWidget(c)
        rf.addLayout(stats_row)

        rf.addWidget(green_label("FLAGS & FINDINGS:", 10))
        self.flags_box = QTextEdit()
        self.flags_box.setReadOnly(True)
        self.flags_box.setFont(mono(10))
        self.flags_box.setMaximumHeight(180)
        self.flags_box.setStyleSheet(f"""
            QTextEdit {{
                background: {C_BG};
                color: {C_WHITE};
                border: 1px solid {C_BORDER};
                border-radius: 4px;
            }}
        """)
        rf.addWidget(self.flags_box)
        root.addWidget(self.result_frame)

        # History table
        root.addWidget(green_label("SCAN HISTORY", 11, True))
        self.hist_tbl = styled_table(["TIME", "URL", "VERDICT", "SCORE"])
        self.hist_tbl.setColumnWidth(0, 140)
        self.hist_tbl.setColumnWidth(2, 100)
        self.hist_tbl.setColumnWidth(3, 60)
        root.addWidget(self.hist_tbl)

    def _scan(self):
        url = self.url_input.text().strip()
        if not url:
            return
        self.scan_btn.setEnabled(False)
        self.scan_btn.setText("⟳  Scanning...")
        self.verdict_lbl.setText("  ⟳  Scanning...")
        self.verdict_lbl.setStyleSheet(f"color: {C_DIM};")
        self._worker = LinkScanWorker(url)
        self._worker.result.connect(self._show_result)
        self._worker.start()

    def _show_result(self, res):
        self.scan_btn.setEnabled(True)
        self.scan_btn.setText("▶  SCAN")

        vc_map = {
            "LEGITIMATE": (C_GREEN,  "✔  LEGITIMATE"),
            "SUSPICIOUS": (C_ORANGE, "⚠  SUSPICIOUS"),
            "MALICIOUS":  (C_RED,    "✘  MALICIOUS"),
        }
        col, vtxt = vc_map.get(res["verdict"], (C_WHITE, res["verdict"]))
        self.verdict_lbl.setText(f"  {vtxt}")
        self.verdict_lbl.setStyleSheet(f"color: {col}; font-size: 18pt; font-weight: bold;")

        score = max(0, res["score"])
        self.score_card.set_value(str(score))
        self.score_card.val_lbl.setStyleSheet(
            f"color: {C_GREEN if score>=70 else C_ORANGE if score>=40 else C_RED}; "
            f"font-size: 22pt; font-weight: bold;")
        self.https_card.set_value("✔  Yes" if res["https"] else "✘  No",
                                   "encrypted" if res["https"] else "unencrypted")
        self.reach_card.set_value("✔  Yes" if res["reachable"] else "✘  No")
        self.domain_card.set_value(res["domain"][:20] or "—")

        self.flags_box.clear()
        for f in res["flags"]:
            self.flags_box.append(f"  {f}")

        # Add to history
        row = 0
        self.hist_tbl.insertRow(0)
        for j, (txt, col2) in enumerate([
            (ts(), C_DIM),
            (res["url"][:60], C_WHITE),
            (res["verdict"], col),
            (str(score), col),
        ]):
            it = QTableWidgetItem(txt)
            it.setForeground(QColor(col2))
            self.hist_tbl.setItem(0, j, it)

# ── TOOLS PAGE ────────────────────────────────────────────────────────────────
class ToolsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"background: {C_BG};")
        self._worker = None
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)

        hdr = QHBoxLayout()
        hdr.addWidget(green_label("🛠  GITHUB TOOL EXPLORER", 14, True))
        hdr.addStretch()
        self.refresh_btn = green_btn("⟳  FETCH REPOS", 140)
        self.refresh_btn.clicked.connect(self._fetch)
        hdr.addWidget(self.refresh_btn)
        root.addLayout(hdr)
        root.addWidget(label(f"Repository: {GITHUB}", C_DIM, 10))
        root.addWidget(h_line())

        self.status_lbl = label("Click 'Fetch Repos' to load tools from GitHub.", C_DIM, 10)
        root.addWidget(self.status_lbl)

        self.tbl = styled_table(["#", "REPO NAME", "DESCRIPTION", "LANGUAGE", "⭐", "UPDATED", "URL"])
        self.tbl.setColumnWidth(0, 30)
        self.tbl.setColumnWidth(1, 200)
        self.tbl.setColumnWidth(3, 80)
        self.tbl.setColumnWidth(4, 40)
        self.tbl.setColumnWidth(5, 100)
        root.addWidget(self.tbl)

        note = label(f"Double-click a row to copy the repo URL to clipboard.", C_DIM, 9)
        root.addWidget(note)
        self.tbl.cellDoubleClicked.connect(self._copy_url)
        self._repos = []

    def _fetch(self):
        self.refresh_btn.setEnabled(False)
        self.refresh_btn.setText("⟳  Fetching...")
        self.status_lbl.setText("Connecting to GitHub API...")
        self._worker = GithubWorker()
        self._worker.result.connect(self._show_repos)
        self._worker.start()

    def _show_repos(self, repos):
        self.refresh_btn.setEnabled(True)
        self.refresh_btn.setText("⟳  FETCH REPOS")
        self._repos = repos
        self.tbl.setRowCount(len(repos))
        self.status_lbl.setText(f"{len(repos)} repo(s) found")
        for i, r in enumerate(repos):
            for j, (txt, col) in enumerate([
                (str(i+1),   C_DIM),
                (r["name"],  C_GREEN),
                (r["desc"],  C_WHITE),
                (r["lang"],  C_MGREEN),
                (r["stars"], C_YELLOW),
                (r["updated"], C_DIM),
                (r["url"],   C_DIM),
            ]):
                it = QTableWidgetItem(txt)
                it.setForeground(QColor(col))
                self.tbl.setItem(i, j, it)

    def _copy_url(self, row, _col):
        if row < len(self._repos):
            url = self._repos[row]["url"]
            QApplication.clipboard().setText(url)
            self.status_lbl.setText(f"✔ Copied: {url}")

# ── TERMINAL PAGE ─────────────────────────────────────────────────────────────
class TerminalPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"background: {C_BG};")
        self._history = []
        self._hist_idx = -1
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(12)

        root.addWidget(green_label("💻  INTERACTIVE TERMINAL", 14, True))
        root.addWidget(label("Type 'help' for commands. Prefix shell commands with !", C_DIM, 10))
        root.addWidget(h_line())

        self.output = QTextEdit()
        self.output.setReadOnly(True)
        self.output.setFont(mono(11))
        self.output.setStyleSheet(f"""
            QTextEdit {{
                background: {C_BLACK};
                color: {C_GREEN};
                border: 1px solid {C_BORDER};
                border-radius: 4px;
                padding: 8px;
            }}
        """)
        root.addWidget(self.output)

        row = QHBoxLayout()
        self.prompt_lbl = label(f"dacknet@ops:~$", C_GREEN, 11, True)
        row.addWidget(self.prompt_lbl)
        self.cmd_input = QLineEdit()
        self.cmd_input.setFont(mono(11))
        self.cmd_input.setStyleSheet(f"""
            QLineEdit {{
                background: {C_BLACK};
                color: {C_GREEN};
                border: none;
                border-bottom: 1px solid {C_MGREEN};
                padding: 4px 6px;
            }}
        """)
        self.cmd_input.returnPressed.connect(self._run)
        self.cmd_input.installEventFilter(self)
        row.addWidget(self.cmd_input)
        root.addLayout(row)
        self._print_welcome()

    def eventFilter(self, obj, ev):
        from PyQt5.QtCore import QEvent
        if obj == self.cmd_input and ev.type() == QEvent.KeyPress:
            from PyQt5.QtCore import Qt as Q
            if ev.key() == Q.Key_Up:
                if self._history:
                    self._hist_idx = max(0, self._hist_idx - 1)
                    self.cmd_input.setText(self._history[self._hist_idx])
                return True
            elif ev.key() == Q.Key_Down:
                if self._history:
                    self._hist_idx = min(len(self._history)-1, self._hist_idx + 1)
                    self.cmd_input.setText(self._history[self._hist_idx])
                return True
        return super().eventFilter(obj, ev)

    def _print_welcome(self):
        self._write(f"DackNet-Ops Interactive Terminal  |  {dts()}", C_GREEN)
        self._write(f"Operative: {OPERATOR}  |  {EMAIL}", C_DIM)
        self._write("Type 'help' for available commands.", C_DIM)
        self._write("")

    def _write(self, text, color=None):
        col = color or C_GREEN
        self.output.setTextColor(QColor(col))
        self.output.append(text)

    def _run(self):
        cmd = self.cmd_input.text().strip()
        self.cmd_input.clear()
        if not cmd:
            return

        self._history.append(cmd)
        self._hist_idx = len(self._history)
        self._write(f"dacknet@ops:~$ {cmd}", C_MGREEN)

        parts = cmd.split()
        verb  = parts[0].lower()

        if verb == "help":
            lines = [
                "Built-in commands:",
                "  help          Show this help",
                "  sysinfo       System information",
                "  netstat       Network interfaces",
                "  whoami        Operative identity",
                "  scan <url>    Link scanner",
                "  ping <host>   Ping host",
                "  whois <host>  DNS resolution",
                "  clear         Clear terminal",
                "  about         About DackNet-Ops",
                "",
                "Shell passthrough: prefix any command with !",
                "  Example: !ls -la   or   !ifconfig",
            ]
            for l in lines:
                self._write(l, C_WHITE)
        elif verb == "clear":
            self.output.clear()
        elif verb == "whoami":
            self._write(f"Operative : {OPERATOR}", C_GREEN)
            self._write(f"Email     : {EMAIL}", C_GREEN)
            self._write(f"Unit      : {COMPANY}", C_GREEN)
        elif verb == "about":
            self._write(f"{COMPANY} — {TAGLINE}", C_GREEN)
            self._write(MISSION, C_WHITE)
            self._write(f"Web: {WEBSITE}", C_DIM)
        elif verb == "sysinfo":
            u = platform.uname()
            self._write(f"OS        : {u.system} {u.release}", C_WHITE)
            self._write(f"Host      : {socket.gethostname()}", C_WHITE)
            self._write(f"Arch      : {u.machine}", C_WHITE)
            self._write(f"Python    : {platform.python_version()}", C_WHITE)
            r = psutil.virtual_memory()
            self._write(f"RAM       : {r.used//(1024**2)}MB / {r.total//(1024**2)}MB ({r.percent}%)", C_WHITE)
        elif verb == "netstat":
            for nm, al in psutil.net_if_addrs().items():
                ipv4 = next((a.address for a in al if a.family==socket.AF_INET), "—")
                st   = psutil.net_if_stats().get(nm)
                up   = "UP" if (st and st.isup) else "DOWN"
                self._write(f"  {nm:<14} {ipv4:<18} {up}", C_GREEN if up=="UP" else C_RED)
        elif verb == "scan":
            if len(parts) < 2:
                self._write("Usage: scan <url>", C_YELLOW)
            else:
                self._write("Scanning...", C_DIM)
                def _do():
                    r = scan_link(parts[1])
                    vc = {"LEGITIMATE": C_GREEN,"SUSPICIOUS": C_ORANGE,"MALICIOUS": C_RED}
                    col2 = vc.get(r["verdict"], C_WHITE)
                    QTimer.singleShot(0, lambda: self._write(
                        f"  Verdict : {r['verdict']}  |  Score: {r['score']}/100", col2))
                    for f in r["flags"]:
                        QTimer.singleShot(0, lambda ff=f: self._write(f"  • {ff}", C_YELLOW))
                t = threading.Thread(target=_do, daemon=True)
                t.start()
        elif verb == "ping":
            if len(parts) < 2:
                self._write("Usage: ping <host>", C_YELLOW)
            else:
                def _ping():
                    flag = "-n" if platform.system()=="Windows" else "-c"
                    try:
                        out = subprocess.check_output(
                            ["ping", flag, "3", parts[1]],
                            stderr=subprocess.STDOUT, timeout=10
                        ).decode(errors="replace")
                        for l in out.splitlines():
                            QTimer.singleShot(0, lambda ll=l: self._write(ll, C_WHITE))
                    except Exception as e:
                        QTimer.singleShot(0, lambda: self._write(str(e), C_RED))
                threading.Thread(target=_ping, daemon=True).start()
        elif verb == "whois":
            if len(parts) < 2:
                self._write("Usage: whois <domain>", C_YELLOW)
            else:
                try:
                    ip = socket.gethostbyname(parts[1])
                    self._write(f"  Domain  : {parts[1]}", C_WHITE)
                    self._write(f"  IP      : {ip}", C_GREEN)
                    try:
                        rev = socket.gethostbyaddr(ip)[0]
                        self._write(f"  Reverse : {rev}", C_WHITE)
                    except Exception:
                        pass
                except Exception as e:
                    self._write(str(e), C_RED)
        elif cmd.startswith("!"):
            shell_cmd = cmd[1:].strip()
            def _shell():
                try:
                    out = subprocess.check_output(
                        shell_cmd, shell=True, stderr=subprocess.STDOUT, timeout=15
                    ).decode(errors="replace")
                    for l in out.splitlines():
                        QTimer.singleShot(0, lambda ll=l: self._write(ll, C_WHITE))
                except subprocess.CalledProcessError as e:
                    out = e.output.decode(errors="replace")
                    for l in out.splitlines():
                        QTimer.singleShot(0, lambda ll=l: self._write(ll, C_RED))
                except Exception as e:
                    QTimer.singleShot(0, lambda: self._write(str(e), C_RED))
            threading.Thread(target=_shell, daemon=True).start()
        else:
            self._write(f"Unknown command: {verb} — type 'help'", C_RED)

        self._write("")
        self.output.verticalScrollBar().setValue(
            self.output.verticalScrollBar().maximum())

# ── WEBSITE / NOTIFICATIONS PAGE ──────────────────────────────────────────────
class NotificationsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"background: {C_BG};")
        self._worker = None
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)

        hdr = QHBoxLayout()
        hdr.addWidget(green_label("🌐  WEBSITE VISITOR NOTIFICATIONS", 14, True))
        hdr.addStretch()
        self.chk_btn = green_btn("⟳  CHECK SITE", 140)
        self.chk_btn.clicked.connect(self._check)
        hdr.addWidget(self.chk_btn)
        root.addLayout(hdr)
        root.addWidget(label(f"Monitoring: {WEBSITE}", C_DIM, 10))
        root.addWidget(h_line())

        # Site status cards
        sr = QHBoxLayout()
        self.status_card = StatCard("SITE STATUS", "—", "",  C_GREEN)
        self.code_card   = StatCard("HTTP CODE",   "—", "",  C_MGREEN)
        self.size_card   = StatCard("PAGE SIZE",   "—", "bytes", C_YELLOW)
        for c in [self.status_card, self.code_card, self.size_card]:
            sr.addWidget(c)
        root.addLayout(sr)

        # Visitor feed
        root.addWidget(green_label("SIMULATED VISITOR FEED", 11, True))
        info = label(
            "ℹ  Real-time visitor tracking requires a backend analytics API.\n"
            "Connect your Google Analytics / Plausible API key in config.json for live data.\n"
            "The feed below is simulated for demonstration.", C_DIM, 9)
        info.setWordWrap(True)
        root.addWidget(info)

        self.vis_tbl = styled_table(["LOCATION", "BROWSER / OS", "PAGE VISITED", "WHEN"])
        root.addWidget(self.vis_tbl)
        self._load_fake_visitors()

    def _check(self):
        self.chk_btn.setEnabled(False)
        self.chk_btn.setText("⟳  Checking...")
        self._worker = WebsiteWorker()
        self._worker.result.connect(self._show_result)
        self._worker.start()

    def _show_result(self, res):
        self.chk_btn.setEnabled(True)
        self.chk_btn.setText("⟳  CHECK SITE")
        if res["ok"]:
            self.status_card.set_value("● ONLINE")
            self.status_card.val_lbl.setStyleSheet(f"color: {C_GREEN}; font-size: 18pt; font-weight: bold;")
            self.code_card.set_value(str(res["code"]))
            self.size_card.set_value(f"{res['size']:,}")
        else:
            self.status_card.set_value("✘ OFFLINE")
            self.status_card.val_lbl.setStyleSheet(f"color: {C_RED}; font-size: 18pt; font-weight: bold;")
            self.code_card.set_value("—")
            self.size_card.set_value("—")

    def _load_fake_visitors(self):
        visitors = [
            ("Lilongwe, MW",     "Chrome 124 / Windows 11",   "/index.html",     "Just now"),
            ("Nairobi, KE",      "Firefox 125 / Ubuntu",      "/about.html",     "3 min ago"),
            ("London, UK",       "Safari 17 / iOS",           "/",               "7 min ago"),
            ("Johannesburg, ZA", "Edge 124 / Windows",        "/contact",        "11 min ago"),
            ("New York, US",     "Chrome 124 / Android",      "/",               "18 min ago"),
            ("Lagos, NG",        "Chrome 123 / Windows",      "/index.html",     "24 min ago"),
            ("Dubai, UAE",       "Samsung Browser / Android", "/services",       "31 min ago"),
            ("Berlin, DE",       "Firefox 125 / macOS",       "/",               "42 min ago"),
        ]
        self.vis_tbl.setRowCount(len(visitors))
        for i, (loc, br, pg, wh) in enumerate(visitors):
            for j, (txt, col) in enumerate([
                (loc, C_WHITE),
                (br,  C_MGREEN),
                (pg,  C_DIM),
                (wh,  C_DIM),
            ]):
                it = QTableWidgetItem(txt)
                it.setForeground(QColor(col))
                self.vis_tbl.setItem(i, j, it)

# ── COMPANY INFO PAGE ─────────────────────────────────────────────────────────
class CompanyPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(f"background: {C_BG};")
        self._build()

    def _build(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)
        root.addWidget(green_label("ℹ  COMPANY INFORMATION", 14, True))
        root.addWidget(h_line())

        mid = QHBoxLayout()
        mid.setSpacing(24)

        # Logo column
        logo_col = QVBoxLayout()
        if os.path.exists(LOGO_PATH):
            lbl = QLabel()
            px  = QPixmap(LOGO_PATH).scaled(220, 220, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            lbl.setPixmap(px)
            lbl.setAlignment(Qt.AlignCenter)
            glow_effect(lbl, C_GREEN, 20)
            logo_col.addWidget(lbl)
        logo_col.addWidget(green_label(COMPANY, 18, True))
        t = label(TAGLINE, C_DIM, 11)
        t.setAlignment(Qt.AlignCenter)
        logo_col.addWidget(t)
        logo_col.addStretch()
        mid.addLayout(logo_col, 1)

        # Details column
        detail_col = QVBoxLayout()
        detail_col.setSpacing(10)

        def info_row(key, val, val_col=C_WHITE):
            f = QFrame()
            f.setStyleSheet(f"background: {C_PANEL}; border: 1px solid {C_BORDER}; border-radius: 4px;")
            lay = QHBoxLayout(f)
            lay.setContentsMargins(12, 8, 12, 8)
            lay.addWidget(green_label(key, 10, True))
            lay.addStretch()
            lay.addWidget(label(val, val_col, 10))
            return f

        detail_col.addWidget(green_label("◈  ABOUT", 12, True))
        mission_box = QFrame()
        mission_box.setStyleSheet(f"background: {C_PANEL}; border: 1px solid {C_BORDER}; border-radius: 4px;")
        mb = QVBoxLayout(mission_box)
        mb.setContentsMargins(12, 10, 12, 10)
        ml = label(MISSION, C_WHITE, 10)
        ml.setWordWrap(True)
        mb.addWidget(ml)
        detail_col.addWidget(mission_box)

        for k, v, c in [
            ("Operator",  OPERATOR,  C_GREEN),
            ("Email",     EMAIL,     C_MGREEN),
            ("Website",   WEBSITE,   C_DIM),
            ("GitHub",    GITHUB,    C_DIM),
        ]:
            detail_col.addWidget(info_row(k, v, c))

        detail_col.addWidget(green_label("◈  SERVICES", 12, True))
        services = [
            "Ethical Penetration Testing",
            "Network Threat Intelligence",
            "Digital Forensics & Incident Response",
            "Vulnerability Assessment & Management",
            "Security Awareness Training",
            "Cyber Defense Strategy Consulting",
        ]
        for s in services:
            detail_col.addWidget(label(f"  ▸  {s}", C_WHITE, 10))

        detail_col.addStretch()
        mid.addLayout(detail_col, 2)
        root.addLayout(mid)

# ══════════════════════════════════════════════════════════════════════════════
#  MAIN WINDOW
# ══════════════════════════════════════════════════════════════════════════════
class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"DackNet-Ops — {TAGLINE}")
        self.resize(1280, 820)
        self.setMinimumSize(1000, 700)
        self.setStyleSheet(f"background: {C_BG}; color: {C_WHITE};")
        self._build()
        self._start_workers()

    def _build(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ── SIDEBAR ──────────────────────────────────────────────────────────
        sidebar = QFrame()
        sidebar.setFixedWidth(220)
        sidebar.setStyleSheet(f"""
            QFrame {{
                background: #020902;
                border-right: 1px solid {C_BORDER};
            }}
        """)
        sl = QVBoxLayout(sidebar)
        sl.setContentsMargins(0, 0, 0, 0)
        sl.setSpacing(0)

        # Brand header
        brand = QFrame()
        brand.setStyleSheet(f"background: #000; border-bottom: 1px solid {C_BORDER};")
        bl = QVBoxLayout(brand)
        bl.setContentsMargins(12, 16, 12, 16)
        bl.setSpacing(4)

        if os.path.exists(LOGO_PATH):
            logo_lbl = QLabel()
            px = QPixmap(LOGO_PATH).scaled(60, 60, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            logo_lbl.setPixmap(px)
            logo_lbl.setAlignment(Qt.AlignCenter)
            bl.addWidget(logo_lbl)

        name_lbl = label("DackNet-Ops", C_GREEN, 13, True)
        name_lbl.setAlignment(Qt.AlignCenter)
        bl.addWidget(name_lbl)
        tag_lbl = label("HACK • DEFEND • DOM.", C_DIM, 8)
        tag_lbl.setAlignment(Qt.AlignCenter)
        bl.addWidget(tag_lbl)
        sl.addWidget(brand)

        # Time display
        self.time_lbl = label("", C_DIM, 9)
        self.time_lbl.setAlignment(Qt.AlignCenter)
        self.time_lbl.setContentsMargins(0, 8, 0, 0)
        sl.addWidget(self.time_lbl)
        self._update_clock()
        clock_timer = QTimer(self)
        clock_timer.timeout.connect(self._update_clock)
        clock_timer.start(1000)

        sl.addSpacing(10)

        # Nav buttons
        nav_items = [
            ("◈", "Dashboard",     0),
            ("⌁", "Network Radar", 1),
            ("⚠", "Alerts Feed",   2),
            ("🔍","Link Scanner",  3),
            ("🛠","Tool Explorer", 4),
            ("💻","Terminal",      5),
            ("🌐","Notifications", 6),
            ("ℹ", "Company Info",  7),
        ]
        self._nav_btns = []
        for icon, lbl_txt, idx in nav_items:
            btn = NavBtn(icon, lbl_txt)
            btn.clicked.connect(lambda checked, i=idx: self._switch(i))
            sl.addWidget(btn)
            self._nav_btns.append(btn)

        sl.addStretch()

        # Alert counter badge
        self.alert_badge = label("⚠  0 alerts", C_YELLOW, 9)
        self.alert_badge.setAlignment(Qt.AlignCenter)
        self.alert_badge.setContentsMargins(0, 0, 0, 8)
        sl.addWidget(self.alert_badge)

        op_lbl = label(f"Operative: {OPERATOR}", C_DIM, 8)
        op_lbl.setAlignment(Qt.AlignCenter)
        op_lbl.setContentsMargins(0, 0, 0, 12)
        sl.addWidget(op_lbl)

        root.addWidget(sidebar)

        # ── CONTENT STACK ─────────────────────────────────────────────────────
        self.stack = QStackedWidget()
        self.stack.setStyleSheet(f"background: {C_BG};")

        self.dash_page   = DashboardPage()
        self.net_page    = NetworkPage()
        self.alert_page  = AlertsPage()
        self.link_page   = LinkScanPage()
        self.tools_page  = ToolsPage()
        self.term_page   = TerminalPage()
        self.notif_page  = NotificationsPage()
        self.co_page     = CompanyPage()

        for p in [self.dash_page, self.net_page, self.alert_page,
                  self.link_page, self.tools_page, self.term_page,
                  self.notif_page, self.co_page]:
            self.stack.addWidget(p)

        root.addWidget(self.stack)

        # Start on dashboard
        self._switch(0)
        self._alert_count = 0

    def _switch(self, idx):
        self.stack.setCurrentIndex(idx)
        for i, btn in enumerate(self._nav_btns):
            btn.setChecked(i == idx)

    def _update_clock(self):
        self.time_lbl.setText(dts())

    def _start_workers(self):
        # Alert worker
        self._alert_worker = AlertWorker()
        self._alert_worker.new_alert.connect(self._on_alert)
        self._alert_worker.start()

        # Sys stats worker
        self._sys_worker = SysWorker()
        self._sys_worker.updated.connect(self._on_sys)
        self._sys_worker.start()

    def _on_alert(self, ts, level, msg):
        self._alert_count += 1
        self.alert_badge.setText(f"⚠  {self._alert_count} alerts")
        self.alert_page.add_alert(ts, level, msg)

    def _on_sys(self, data):
        self.dash_page.update_stats(data)
        self.net_page.update_stats(data)

# ══════════════════════════════════════════════════════════════════════════════
#  ENTRY POINT
# ══════════════════════════════════════════════════════════════════════════════
def main():
    app = QApplication(sys.argv)
    app.setApplicationName("DackNet-Ops")
    app.setStyle("Fusion")

    # Dark palette
    pal = QPalette()
    pal.setColor(QPalette.Window,        QColor(C_BG))
    pal.setColor(QPalette.WindowText,    QColor(C_WHITE))
    pal.setColor(QPalette.Base,          QColor(C_BG))
    pal.setColor(QPalette.Text,          QColor(C_WHITE))
    pal.setColor(QPalette.Button,        QColor(C_PANEL))
    pal.setColor(QPalette.ButtonText,    QColor(C_GREEN))
    pal.setColor(QPalette.Highlight,     QColor(C_DGREEN))
    pal.setColor(QPalette.HighlightedText, QColor(C_WHITE))
    app.setPalette(pal)

    # Login gate
    login = LoginDialog()
    if login.exec_() != QDialog.Accepted:
        sys.exit(0)

    win = MainWindow()
    win.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
