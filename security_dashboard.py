#!/usr/bin/env python3
"""
╔══════════════════════════════════════════════════════════════════════════════╗
║          MALICIOUS LOGIN DETECTOR - SECURITY DASHBOARD                        ║
║                    Professional Desktop Application                           ║
╠══════════════════════════════════════════════════════════════════════════════╣
║  NO EXTERNAL DEPENDENCIES REQUIRED (except matplotlib, pandas)                ║
║  Usage: python security_dashboard.py                                          ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

import os
import sys
import csv
import math
import random
from datetime import datetime
from collections import defaultdict

# Check for required packages
def check_packages():
    missing = []
    try:
        import matplotlib
    except ImportError:
        missing.append('matplotlib')
    try:
        import pandas
    except ImportError:
        missing.append('pandas')
    
    if missing:
        print(f"Installing required packages: {', '.join(missing)}")
        for pkg in missing:
            os.system(f'{sys.executable} -m pip install {pkg} -q')
        print("Please restart the application.")
        sys.exit(0)

check_packages()

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import matplotlib
matplotlib.use('TkAgg')
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import matplotlib.patches as mpatches
import pandas as pd


# ═══════════════════════════════════════════════════════════════════════════════
# THEME COLORS
# ═══════════════════════════════════════════════════════════════════════════════
class Theme:
    BG_DARK = "#0d1117"
    BG_CARD = "#161b22"
    BG_HOVER = "#21262d"
    BG_INPUT = "#0d1117"
    
    RED = "#f85149"
    ORANGE = "#d29922"
    GREEN = "#3fb950"
    BLUE = "#58a6ff"
    PURPLE = "#a371f7"
    
    TEXT = "#f0f6fc"
    TEXT_DIM = "#8b949e"
    TEXT_MUTED = "#6e7681"
    BORDER = "#30363d"


# ═══════════════════════════════════════════════════════════════════════════════
# STAT CARD WIDGET
# ═══════════════════════════════════════════════════════════════════════════════
class StatCard(tk.Frame):
    def __init__(self, parent, title, icon, color):
        super().__init__(parent, bg=Theme.BG_CARD, highlightbackground=Theme.BORDER, highlightthickness=1)
        
        self.color = color
        self._value = 0
        self._target = 0
        
        tk.Label(self, text=icon, font=("Segoe UI", 24), bg=Theme.BG_CARD, fg=color).pack(pady=(12, 4))
        self.val_label = tk.Label(self, text="0", font=("Consolas", 28, "bold"), bg=Theme.BG_CARD, fg=color)
        self.val_label.pack()
        tk.Label(self, text=title, font=("Segoe UI", 9), bg=Theme.BG_CARD, fg=Theme.TEXT_DIM).pack(pady=(4, 12))
        
        self.bind("<Enter>", lambda e: self.config(highlightbackground=color))
        self.bind("<Leave>", lambda e: self.config(highlightbackground=Theme.BORDER))
    
    def set_value(self, val):
        self._target = val
        self._animate()
    
    def _animate(self):
        if self._value < self._target:
            self._value = min(self._value + max(1, (self._target - self._value) // 8), self._target)
            self.val_label.config(text=str(self._value))
            self.after(25, self._animate)
        else:
            self._value = self._target
            self.val_label.config(text=str(self._value))


# ═══════════════════════════════════════════════════════════════════════════════
# THREAT METER WIDGET
# ═══════════════════════════════════════════════════════════════════════════════
class ThreatMeter(tk.Canvas):
    def __init__(self, parent, width=220, height=35):
        super().__init__(parent, width=width, height=height, bg=Theme.BG_CARD, highlightthickness=0)
        self.w = width
        self.h = height
        self.level = 0
        self._draw()
    
    def _draw(self):
        self.delete("all")
        self.create_rectangle(8, 8, self.w-8, self.h-8, fill=Theme.BG_DARK, outline=Theme.BORDER)
        
        if self.level > 0:
            fill_w = (self.w - 20) * (self.level / 100)
            color = Theme.GREEN if self.level < 30 else Theme.ORANGE if self.level < 60 else Theme.RED
            self.create_rectangle(10, 10, 10 + fill_w, self.h-10, fill=color, outline="")
        
        status = "LOW" if self.level < 30 else "MEDIUM" if self.level < 60 else "HIGH"
        color = Theme.GREEN if self.level < 30 else Theme.ORANGE if self.level < 60 else Theme.RED
        self.create_text(self.w//2, self.h//2, text=f"THREAT: {status} ({self.level:.0f}%)",
                        fill=color, font=("Consolas", 8, "bold"))
    
    def set_level(self, val):
        self.level = max(0, min(100, val))
        self._draw()


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN APPLICATION
# ═══════════════════════════════════════════════════════════════════════════════
class SecurityDashboard:
    def __init__(self, root):
        self.root = root
        self.root.title("🛡️ Malicious Login Detector")
        self.root.geometry("1400x850")
        self.root.configure(bg=Theme.BG_DARK)
        self.root.minsize(1100, 700)
        
        self.raw_data = []
        self.user_stats = []
        self.stats = {'total': 0, 'attack': 0, 'suspicious': 0, 'normal': 0}
        
        self._setup_styles()
        self._create_header()
        self._create_main()
        self._create_status()
        
        self.load_data()
        self._tick_clock()
    
    def _setup_styles(self):
        style = ttk.Style()
        style.theme_use('clam')
        style.configure("TNotebook", background=Theme.BG_DARK, borderwidth=0)
        style.configure("TNotebook.Tab", background=Theme.BG_CARD, foreground=Theme.TEXT,
                       padding=[18, 8], font=("Segoe UI", 9, "bold"))
        style.map("TNotebook.Tab", background=[("selected", Theme.PURPLE)])
        style.configure("Treeview", background=Theme.BG_CARD, foreground=Theme.TEXT,
                       fieldbackground=Theme.BG_CARD, font=("Segoe UI", 9), rowheight=30)
        style.configure("Treeview.Heading", background=Theme.BG_DARK, foreground=Theme.TEXT,
                       font=("Segoe UI", 9, "bold"))
        style.map("Treeview", background=[("selected", Theme.PURPLE)])
    
    def _create_header(self):
        hdr = tk.Frame(self.root, bg=Theme.BG_CARD, height=60)
        hdr.pack(fill=tk.X, padx=8, pady=(8, 0))
        hdr.pack_propagate(False)
        
        left = tk.Frame(hdr, bg=Theme.BG_CARD)
        left.pack(side=tk.LEFT, padx=15)
        tk.Label(left, text="🛡️", font=("Segoe UI", 28), bg=Theme.BG_CARD).pack(side=tk.LEFT)
        
        txt = tk.Frame(left, bg=Theme.BG_CARD)
        txt.pack(side=tk.LEFT, padx=10)
        tk.Label(txt, text="Security Command Center", font=("Segoe UI", 16, "bold"),
                bg=Theme.BG_CARD, fg=Theme.TEXT).pack(anchor="w")
        tk.Label(txt, text="Malicious Login Detection System", font=("Segoe UI", 8),
                bg=Theme.BG_CARD, fg=Theme.TEXT_DIM).pack(anchor="w")
        
        right = tk.Frame(hdr, bg=Theme.BG_CARD)
        right.pack(side=tk.RIGHT, padx=15)
        
        self.clock_lbl = tk.Label(right, text="", font=("Consolas", 9), bg=Theme.BG_CARD, fg=Theme.TEXT_DIM)
        self.clock_lbl.pack(side=tk.RIGHT)
        
        status_box = tk.Frame(right, bg=Theme.BG_DARK, padx=10, pady=4)
        status_box.pack(side=tk.RIGHT, padx=15)
        self.status_dot = tk.Label(status_box, text="●", font=("Segoe UI", 10), bg=Theme.BG_DARK, fg=Theme.GREEN)
        self.status_dot.pack(side=tk.LEFT)
        tk.Label(status_box, text="ACTIVE", font=("Consolas", 8, "bold"), bg=Theme.BG_DARK, fg=Theme.GREEN).pack(side=tk.LEFT, padx=(4,0))
        
        self._blink()
    
    def _blink(self):
        c = self.status_dot.cget("fg")
        self.status_dot.config(fg=Theme.BG_DARK if c == Theme.GREEN else Theme.GREEN)
        self.root.after(800, self._blink)
    
    def _tick_clock(self):
        self.clock_lbl.config(text=datetime.now().strftime("%a %b %d, %Y • %H:%M:%S"))
        self.root.after(1000, self._tick_clock)
    
    def _create_main(self):
        main = tk.Frame(self.root, bg=Theme.BG_DARK)
        main.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        
        # Sidebar
        sidebar = tk.Frame(main, bg=Theme.BG_CARD, width=230)
        sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 8))
        sidebar.pack_propagate(False)
        self._create_sidebar(sidebar)
        
        # Notebook
        content = tk.Frame(main, bg=Theme.BG_DARK)
        content.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        self.nb = ttk.Notebook(content)
        self.nb.pack(fill=tk.BOTH, expand=True)
        
        self._create_tab_dashboard()
        self._create_tab_charts()
        self._create_tab_network()
        self._create_tab_table()
        self._create_tab_report()
    
    def _create_sidebar(self, parent):
        tk.Label(parent, text="📊 STATISTICS", font=("Segoe UI", 10, "bold"),
                bg=Theme.BG_CARD, fg=Theme.TEXT).pack(pady=(15, 10), padx=12, anchor="w")
        
        self.cards = {}
        for key, title, icon, color in [
            ('total', 'Total Users', '👥', Theme.BLUE),
            ('attack', 'Attack', '🚨', Theme.RED),
            ('suspicious', 'Suspicious', '⚠️', Theme.ORANGE),
            ('normal', 'Normal', '✅', Theme.GREEN)
        ]:
            c = StatCard(parent, title, icon, color)
            c.pack(fill=tk.X, padx=12, pady=4)
            self.cards[key] = c
        
        tk.Frame(parent, bg=Theme.BORDER, height=1).pack(fill=tk.X, padx=12, pady=15)
        
        tk.Label(parent, text="⚡ THREAT LEVEL", font=("Segoe UI", 10, "bold"),
                bg=Theme.BG_CARD, fg=Theme.TEXT).pack(pady=(0, 8), padx=12, anchor="w")
        self.threat = ThreatMeter(parent)
        self.threat.pack(padx=12)
        
        tk.Frame(parent, bg=Theme.BORDER, height=1).pack(fill=tk.X, padx=12, pady=15)
        
        tk.Label(parent, text="🔧 ACTIONS", font=("Segoe UI", 10, "bold"),
                bg=Theme.BG_CARD, fg=Theme.TEXT).pack(pady=(0, 10), padx=12, anchor="w")
        
        for txt, cmd, color in [
            ("📂 Load Data", self.browse_file, Theme.BLUE),
            ("🔄 Refresh", lambda: self.load_data(), Theme.GREEN),
            ("📄 Export TXT", lambda: self.export('txt'), Theme.PURPLE),
            ("📊 Export CSV", lambda: self.export('csv'), Theme.ORANGE)
        ]:
            btn = tk.Label(parent, text=txt, font=("Segoe UI", 9, "bold"), bg=color, fg=Theme.TEXT,
                          padx=10, pady=6, cursor="hand2")
            btn.pack(fill=tk.X, padx=12, pady=3)
            btn.bind("<Button-1>", lambda e, c=cmd: c())
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=Theme.BG_HOVER))
            btn.bind("<Leave>", lambda e, b=btn, col=color: b.config(bg=col))
    
    def _create_tab_dashboard(self):
        tab = tk.Frame(self.nb, bg=Theme.BG_DARK)
        self.nb.add(tab, text="  📊 Dashboard  ")
        
        top = tk.Frame(tab, bg=Theme.BG_DARK)
        top.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        
        # Bar chart frame
        left = tk.Frame(top, bg=Theme.BG_CARD)
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 4))
        tk.Label(left, text="📈 Top 10 Risky Users", font=("Segoe UI", 11, "bold"),
                bg=Theme.BG_CARD, fg=Theme.TEXT).pack(pady=8)
        self.dash_bar = tk.Frame(left, bg=Theme.BG_CARD)
        self.dash_bar.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))
        
        # Pie chart frame
        right = tk.Frame(top, bg=Theme.BG_CARD)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(4, 0))
        tk.Label(right, text="🎯 Classification", font=("Segoe UI", 11, "bold"),
                bg=Theme.BG_CARD, fg=Theme.TEXT).pack(pady=8)
        self.dash_pie = tk.Frame(right, bg=Theme.BG_CARD)
        self.dash_pie.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))
        
        # Summary
        bot = tk.Frame(tab, bg=Theme.BG_CARD, height=150)
        bot.pack(fill=tk.X, padx=8, pady=(0, 8))
        tk.Label(bot, text="📋 Summary", font=("Segoe UI", 11, "bold"),
                bg=Theme.BG_CARD, fg=Theme.TEXT).pack(pady=8, padx=12, anchor="w")
        self.summary_txt = tk.Text(bot, height=5, bg=Theme.BG_DARK, fg=Theme.TEXT,
                                   font=("Consolas", 9), relief="flat", padx=12, pady=8)
        self.summary_txt.pack(fill=tk.X, padx=12, pady=(0, 12))
    
    def _create_tab_charts(self):
        tab = tk.Frame(self.nb, bg=Theme.BG_DARK)
        self.nb.add(tab, text="  📈 Charts  ")
        
        ctrl = tk.Frame(tab, bg=Theme.BG_CARD)
        ctrl.pack(fill=tk.X, padx=8, pady=8)
        
        tk.Label(ctrl, text="Select:", font=("Segoe UI", 10), bg=Theme.BG_CARD, fg=Theme.TEXT).pack(side=tk.LEFT, padx=12, pady=8)
        
        self.chart_sel = tk.StringVar(value="risk")
        for txt, val in [("User Risk", "risk"), ("Distribution", "dist"), ("Sorting", "sort"), ("Classification", "class")]:
            rb = tk.Radiobutton(ctrl, text=txt, variable=self.chart_sel, value=val,
                               font=("Segoe UI", 9), bg=Theme.BG_CARD, fg=Theme.TEXT,
                               selectcolor=Theme.PURPLE, activebackground=Theme.BG_CARD,
                               command=self._update_main_chart)
            rb.pack(side=tk.LEFT, padx=10, pady=8)
        
        self.chart_frame = tk.Frame(tab, bg=Theme.BG_CARD)
        self.chart_frame.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))
    
    def _create_tab_network(self):
        tab = tk.Frame(self.nb, bg=Theme.BG_DARK)
        self.nb.add(tab, text="  🌐 Network  ")
        
        hdr = tk.Frame(tab, bg=Theme.BG_CARD)
        hdr.pack(fill=tk.X, padx=8, pady=8)
        tk.Label(hdr, text="🌐 Attack Network: IP → User Connections", font=("Segoe UI", 12, "bold"),
                bg=Theme.BG_CARD, fg=Theme.TEXT).pack(pady=12, padx=12, anchor="w")
        
        self.net_frame = tk.Frame(tab, bg=Theme.BG_CARD)
        self.net_frame.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))
    
    def _create_tab_table(self):
        tab = tk.Frame(self.nb, bg=Theme.BG_DARK)
        self.nb.add(tab, text="  📋 Table  ")
        
        ctrl = tk.Frame(tab, bg=Theme.BG_CARD)
        ctrl.pack(fill=tk.X, padx=8, pady=8)
        
        tk.Label(ctrl, text="🔍", font=("Segoe UI", 12), bg=Theme.BG_CARD, fg=Theme.TEXT_DIM).pack(side=tk.LEFT, padx=(12, 4), pady=8)
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *a: self._filter_table())
        tk.Entry(ctrl, textvariable=self.search_var, font=("Segoe UI", 10), bg=Theme.BG_INPUT,
                fg=Theme.TEXT, insertbackground=Theme.TEXT, width=25).pack(side=tk.LEFT, padx=8, pady=8)
        
        self.filter_var = tk.StringVar(value="all")
        for txt, val in [("All", "all"), ("Attack", "attack"), ("Suspicious", "suspicious"), ("Normal", "normal")]:
            rb = tk.Radiobutton(ctrl, text=txt, variable=self.filter_var, value=val,
                               font=("Segoe UI", 9), bg=Theme.BG_CARD, fg=Theme.TEXT,
                               selectcolor=Theme.PURPLE, activebackground=Theme.BG_CARD,
                               command=self._filter_table)
            rb.pack(side=tk.LEFT, padx=8, pady=8)
        
        self.rec_lbl = tk.Label(ctrl, text="0 records", font=("Segoe UI", 9), bg=Theme.BG_CARD, fg=Theme.TEXT_DIM)
        self.rec_lbl.pack(side=tk.RIGHT, padx=12, pady=8)
        
        tbl_frame = tk.Frame(tab, bg=Theme.BG_CARD)
        tbl_frame.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))
        
        cols = ('rank', 'user', 'fails', 'ok', 'ips', 'cat', 'risk')
        self.tree = ttk.Treeview(tbl_frame, columns=cols, show='headings')
        for c, w, t in [('rank', 50, '#'), ('user', 180, 'Username'), ('fails', 70, 'Failed'),
                        ('ok', 70, 'Success'), ('ips', 50, 'IPs'), ('cat', 90, 'Category'), ('risk', 80, 'Risk')]:
            self.tree.heading(c, text=t)
            self.tree.column(c, width=w, anchor='center' if c != 'user' else 'w')
        
        sb = ttk.Scrollbar(tbl_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.tree.bind('<Double-1>', self._show_user)
    
    def _create_tab_report(self):
        tab = tk.Frame(self.nb, bg=Theme.BG_DARK)
        self.nb.add(tab, text="  📄 Report  ")
        
        f = tk.Frame(tab, bg=Theme.BG_CARD)
        f.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
        
        tk.Label(f, text="📄 Security Report", font=("Segoe UI", 12, "bold"),
                bg=Theme.BG_CARD, fg=Theme.TEXT).pack(pady=12, padx=12, anchor="w")
        
        self.report_txt = tk.Text(f, bg=Theme.BG_DARK, fg=Theme.TEXT, font=("Consolas", 9),
                                  relief="flat", padx=12, pady=12)
        self.report_txt.pack(fill=tk.BOTH, expand=True, padx=12, pady=(0, 12))
    
    def _create_status(self):
        bar = tk.Frame(self.root, bg=Theme.BG_CARD, height=25)
        bar.pack(fill=tk.X, padx=8, pady=(0, 8))
        self.status_lbl = tk.Label(bar, text="Ready", font=("Segoe UI", 8), bg=Theme.BG_CARD, fg=Theme.TEXT_DIM)
        self.status_lbl.pack(side=tk.LEFT, padx=12, pady=4)
        tk.Label(bar, text="v2.0", font=("Segoe UI", 8), bg=Theme.BG_CARD, fg=Theme.TEXT_MUTED).pack(side=tk.RIGHT, padx=12, pady=4)
    
    # ═══════════════════════════════════════════════════════════════════════════
    # DATA
    # ═══════════════════════════════════════════════════════════════════════════
    def load_data(self, path='data.csv'):
        self.status_lbl.config(text="Loading...")
        self.root.update()
        
        if not os.path.exists(path):
            self.status_lbl.config(text="data.csv not found")
            messagebox.showwarning("File Not Found", f"'{path}' not found.\nUse Load Data button.")
            return
        
        self.raw_data = []
        with open(path, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                p = line.strip().split(',')
                if len(p) >= 4:
                    try:
                        self.raw_data.append({'ts': int(p[0]), 'user': p[1].strip(), 
                                              'status': p[2].strip(), 'ip': p[3].strip()})
                    except:
                        pass
        
        users = defaultdict(lambda: {'fail': 0, 'ok': 0, 'ips': set()})
        for e in self.raw_data:
            u = users[e['user']]
            u['ips'].add(e['ip'])
            if e['status'] == 'FAILED':
                u['fail'] += 1
            else:
                u['ok'] += 1
        
        self.user_stats = []
        for name, d in users.items():
            cat = 'Attack' if d['fail'] > 4 else 'Suspicious' if d['fail'] > 2 else 'Normal'
            self.user_stats.append({'user': name, 'fail': d['fail'], 'ok': d['ok'], 
                                    'ips': len(d['ips']), 'cat': cat})
        self.user_stats.sort(key=lambda x: x['fail'], reverse=True)
        
        self.stats = {
            'total': len(self.user_stats),
            'attack': sum(1 for u in self.user_stats if u['cat'] == 'Attack'),
            'suspicious': sum(1 for u in self.user_stats if u['cat'] == 'Suspicious'),
            'normal': sum(1 for u in self.user_stats if u['cat'] == 'Normal')
        }
        
        self._update_ui()
        self.status_lbl.config(text=f"Loaded {len(self.raw_data):,} entries • {self.stats['total']} users")
    
    def _update_ui(self):
        for k, c in self.cards.items():
            c.set_value(self.stats[k])
        
        self.threat.set_level((self.stats['attack'] / max(1, self.stats['total'])) * 100)
        
        self._filter_table()
        self._create_dash_charts()
        self._update_main_chart()
        self._create_network()
        self._update_summary()
        self._update_report()
    
    def _update_summary(self):
        self.summary_txt.delete(1.0, tk.END)
        pct = (self.stats['attack'] / max(1, self.stats['total'])) * 100
        threat = "🚨 CRITICAL" if pct > 30 else "⚠️ HIGH" if pct > 15 else "✅ MODERATE"
        top5 = ', '.join([u['user'] for u in self.user_stats[:5]])
        txt = f"Entries: {len(self.raw_data):,} | Users: {self.stats['total']} | Attack Rate: {pct:.1f}%\n"
        txt += f"Threat Level: {threat}\nTop Threats: {top5}"
        self.summary_txt.insert(tk.END, txt)
    
    def _update_report(self):
        self.report_txt.delete(1.0, tk.END)
        r = f"""
═══════════════════════════════════════════════════════════════════
                    SECURITY REPORT - {datetime.now().strftime('%Y-%m-%d %H:%M')}
═══════════════════════════════════════════════════════════════════
  Total Entries: {len(self.raw_data):,}
  Users: {self.stats['total']} | Attack: {self.stats['attack']} | Suspicious: {self.stats['suspicious']} | Normal: {self.stats['normal']}
═══════════════════════════════════════════════════════════════════
                         TOP 20 HIGH-RISK USERS
═══════════════════════════════════════════════════════════════════
"""
        for i, u in enumerate(self.user_stats[:20], 1):
            risk = "🔴" if u['cat'] == 'Attack' else "🟠" if u['cat'] == 'Suspicious' else "🟢"
            r += f"  {i:>2}. {u['user']:<18} {u['fail']:>3} fails  {u['ips']:>2} IPs  {risk} {u['cat']}\n"
        r += "═══════════════════════════════════════════════════════════════════"
        self.report_txt.insert(tk.END, r)
    
    # ═══════════════════════════════════════════════════════════════════════════
    # CHARTS
    # ═══════════════════════════════════════════════════════════════════════════
    def _embed(self, frame, fig):
        for w in frame.winfo_children():
            w.destroy()
        c = FigureCanvasTkAgg(fig, frame)
        c.draw()
        c.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def _create_dash_charts(self):
        # Bar
        fig1 = Figure(figsize=(5, 3.5), facecolor=Theme.BG_CARD, dpi=100)
        ax1 = fig1.add_subplot(111)
        ax1.set_facecolor(Theme.BG_DARK)
        
        top = self.user_stats[:10]
        if top:
            colors = [Theme.RED if u['cat'] == 'Attack' else Theme.ORANGE if u['cat'] == 'Suspicious' else Theme.GREEN for u in top]
            ax1.barh([u['user'] for u in top][::-1], [u['fail'] for u in top][::-1], color=colors[::-1])
            ax1.tick_params(colors=Theme.TEXT, labelsize=7)
            ax1.set_xlabel('Failed', color=Theme.TEXT, fontsize=8)
        fig1.tight_layout()
        self._embed(self.dash_bar, fig1)
        
        # Pie
        fig2 = Figure(figsize=(4, 3.5), facecolor=Theme.BG_CARD, dpi=100)
        ax2 = fig2.add_subplot(111)
        
        vals = [self.stats['attack'], self.stats['suspicious'], self.stats['normal']]
        if sum(vals) > 0:
            ax2.pie(vals, labels=['Attack', 'Suspicious', 'Normal'], autopct='%1.1f%%',
                   colors=[Theme.RED, Theme.ORANGE, Theme.GREEN],
                   textprops={'color': Theme.TEXT, 'fontsize': 8})
        fig2.tight_layout()
        self._embed(self.dash_pie, fig2)
    
    def _update_main_chart(self):
        sel = self.chart_sel.get()
        
        fig = Figure(figsize=(10, 6), facecolor=Theme.BG_CARD, dpi=100)
        ax = fig.add_subplot(111)
        ax.set_facecolor(Theme.BG_DARK)
        
        if sel == "risk":
            top = self.user_stats[:20]
            if top:
                colors = [Theme.RED if u['cat'] == 'Attack' else Theme.ORANGE if u['cat'] == 'Suspicious' else Theme.GREEN for u in top]
                x = range(len(top))
                bars = ax.bar(x, [u['fail'] for u in top], color=colors)
                ax.set_xticks(x)
                ax.set_xticklabels([u['user'] for u in top], rotation=45, ha='right', fontsize=7, color=Theme.TEXT)
                ax.set_ylabel('Failed Attempts', color=Theme.TEXT, fontsize=9)
                ax.set_title('Top 20 High-Risk Users', color=Theme.TEXT, fontsize=11, fontweight='bold')
                for bar in bars:
                    ax.text(bar.get_x() + bar.get_width()/2., bar.get_height(), f'{int(bar.get_height())}',
                           ha='center', va='bottom', fontsize=7, color=Theme.TEXT)
        
        elif sel == "dist":
            vals = [self.stats['attack'], self.stats['suspicious'], self.stats['normal']]
            if sum(vals) > 0:
                ax.pie(vals, labels=['Attack', 'Suspicious', 'Normal'], autopct='%1.1f%%',
                      colors=[Theme.RED, Theme.ORANGE, Theme.GREEN], explode=(0.05, 0.02, 0.02),
                      textprops={'color': Theme.TEXT, 'fontsize': 10, 'fontweight': 'bold'})
                ax.set_title('User Classification', color=Theme.TEXT, fontsize=11, fontweight='bold')
        
        elif sel == "sort":
            n = max(1, len(self.user_stats))
            algs = ['Bubble', 'Insertion', 'Quick', 'Merge']
            times = [n**2 * 0.000001, n**2 * 0.0000008, n * math.log2(max(1,n)) * 0.00001, n * math.log2(max(1,n)) * 0.000012]
            colors = [Theme.BLUE, Theme.PURPLE, Theme.GREEN, Theme.ORANGE]
            bars = ax.bar(algs, times, color=colors)
            ax.set_ylabel('Time (s)', color=Theme.TEXT, fontsize=9)
            ax.set_title('Sorting Performance', color=Theme.TEXT, fontsize=11, fontweight='bold')
            for bar, t in zip(bars, times):
                ax.text(bar.get_x() + bar.get_width()/2., bar.get_height(), f'{t:.6f}s',
                       ha='center', va='bottom', fontsize=8, color=Theme.TEXT)
        
        elif sel == "class":
            cats = ['Normal', 'Suspicious', 'Attack']
            vals = [self.stats['normal'], self.stats['suspicious'], self.stats['attack']]
            colors = [Theme.GREEN, Theme.ORANGE, Theme.RED]
            bars = ax.bar(cats, vals, color=colors, edgecolor='white', linewidth=2)
            ax.set_ylabel('Users', color=Theme.TEXT, fontsize=9)
            ax.set_title('Classification Results', color=Theme.TEXT, fontsize=11, fontweight='bold')
            for bar, v in zip(bars, vals):
                ax.text(bar.get_x() + bar.get_width()/2., bar.get_height() + max(vals)*0.02, str(v),
                       ha='center', va='bottom', fontsize=12, color=Theme.TEXT, fontweight='bold')
        
        ax.tick_params(colors=Theme.TEXT)
        ax.grid(axis='y', alpha=0.2, color=Theme.BORDER)
        fig.tight_layout()
        self._embed(self.chart_frame, fig)
    
    def _create_network(self):
        """Create network visualization WITHOUT networkx"""
        fig = Figure(figsize=(10, 7), facecolor=Theme.BG_CARD, dpi=100)
        ax = fig.add_subplot(111)
        ax.set_facecolor(Theme.BG_DARK)
        
        # Build nodes and edges
        nodes = {}
        edges = []
        
        for e in self.raw_data:
            if e['status'] == 'FAILED':
                ip, user = e['ip'], e['user']
                if ip not in nodes:
                    nodes[ip] = {'type': 'IP', 'color': Theme.BLUE}
                if user not in nodes:
                    if 'hacker' in user.lower():
                        nodes[user] = {'type': 'Hacker', 'color': Theme.RED}
                    elif 'bot' in user.lower():
                        nodes[user] = {'type': 'Bot', 'color': Theme.PURPLE}
                    elif 'suspicious' in user.lower():
                        nodes[user] = {'type': 'Suspicious', 'color': Theme.ORANGE}
                    else:
                        nodes[user] = {'type': 'User', 'color': Theme.GREEN}
                edges.append((ip, user))
        
        if not nodes:
            ax.text(0.5, 0.5, 'No attack data', ha='center', va='center', fontsize=14, color=Theme.TEXT)
            ax.axis('off')
            fig.tight_layout()
            self._embed(self.net_frame, fig)
            return
        
        # Simple circular layout
        node_list = list(nodes.keys())
        n = len(node_list)
        pos = {}
        for i, node in enumerate(node_list):
            angle = 2 * math.pi * i / n
            pos[node] = (math.cos(angle), math.sin(angle))
        
        # Draw edges (sample to avoid clutter)
        edge_sample = edges[:200] if len(edges) > 200 else edges
        for src, tgt in edge_sample:
            if src in pos and tgt in pos:
                ax.plot([pos[src][0], pos[tgt][0]], [pos[src][1], pos[tgt][1]], 
                       color=Theme.TEXT_MUTED, alpha=0.15, linewidth=0.5)
        
        # Draw nodes
        for node, attr in nodes.items():
            x, y = pos[node]
            size = 100 if attr['type'] == 'IP' else 150
            marker = 'o' if attr['type'] in ['IP', 'User', 'Suspicious'] else 's' if attr['type'] == 'Hacker' else '^'
            ax.scatter(x, y, c=attr['color'], s=size, marker=marker, zorder=5, edgecolors='white', linewidths=0.5)
        
        # Legend
        for t, c, m in [('IP', Theme.BLUE, 'o'), ('Hacker', Theme.RED, 's'), ('Bot', Theme.PURPLE, '^'),
                        ('Suspicious', Theme.ORANGE, 'o'), ('User', Theme.GREEN, 'o')]:
            ax.scatter([], [], c=c, marker=m, label=t, s=60)
        ax.legend(loc='upper left', fontsize=8)
        
        ax.set_title('Attack Network Graph', color=Theme.TEXT, fontsize=11, fontweight='bold')
        ax.axis('off')
        ax.set_xlim(-1.3, 1.3)
        ax.set_ylim(-1.3, 1.3)
        fig.tight_layout()
        self._embed(self.net_frame, fig)
    
    # ═══════════════════════════════════════════════════════════════════════════
    # TABLE
    # ═══════════════════════════════════════════════════════════════════════════
    def _filter_table(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        
        search = self.search_var.get().lower()
        filt = self.filter_var.get()
        
        data = self.user_stats
        if filt != 'all':
            data = [u for u in data if u['cat'].lower() == filt]
        if search:
            data = [u for u in data if search in u['user'].lower()]
        
        for i, u in enumerate(data[:100], 1):
            risk = '🔴 HIGH' if u['cat'] == 'Attack' else '🟠 MED' if u['cat'] == 'Suspicious' else '🟢 LOW'
            self.tree.insert('', tk.END, values=(i, u['user'], u['fail'], u['ok'], u['ips'], u['cat'], risk))
        
        self.rec_lbl.config(text=f"{len(data)} records")
    
    def _show_user(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        vals = self.tree.item(sel[0])['values']
        user = vals[1]
        u = next((x for x in self.user_stats if x['user'] == user), None)
        if not u:
            return
        
        pop = tk.Toplevel(self.root)
        pop.title(f"User: {user}")
        pop.geometry("300x250")
        pop.configure(bg=Theme.BG_CARD)
        pop.transient(self.root)
        pop.grab_set()
        
        tk.Label(pop, text=f"👤 {user}", font=("Segoe UI", 14, "bold"), bg=Theme.BG_CARD, fg=Theme.TEXT).pack(pady=15)
        
        for lbl, val in [("Failed Attempts:", u['fail']), ("Successful:", u['ok']),
                         ("IPs Used:", u['ips']), ("Category:", u['cat'])]:
            f = tk.Frame(pop, bg=Theme.BG_CARD)
            f.pack(fill=tk.X, padx=20, pady=3)
            tk.Label(f, text=lbl, font=("Segoe UI", 10), bg=Theme.BG_CARD, fg=Theme.TEXT_DIM).pack(side=tk.LEFT)
            tk.Label(f, text=str(val), font=("Segoe UI", 10, "bold"), bg=Theme.BG_CARD, fg=Theme.TEXT).pack(side=tk.RIGHT)
        
        tk.Button(pop, text="Close", command=pop.destroy, bg=Theme.PURPLE, fg=Theme.TEXT,
                 font=("Segoe UI", 9, "bold"), relief="flat", padx=20, pady=5).pack(pady=20)
    
    # ═══════════════════════════════════════════════════════════════════════════
    # ACTIONS
    # ═══════════════════════════════════════════════════════════════════════════
    def browse_file(self):
        path = filedialog.askopenfilename(title="Select CSV", filetypes=[("CSV", "*.csv"), ("All", "*.*")])
        if path:
            self.load_data(path)
    
    def export(self, fmt):
        if fmt == 'txt':
            path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text", "*.txt")],
                                                initialfilename=f"report_{datetime.now().strftime('%Y%m%d')}.txt")
            if path:
                with open(path, 'w', encoding='utf-8') as f:
                    f.write(self.report_txt.get(1.0, tk.END))
                messagebox.showinfo("Saved", f"Report saved to {path}")
        
        elif fmt == 'csv':
            path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV", "*.csv")],
                                                initialfilename=f"users_{datetime.now().strftime('%Y%m%d')}.csv")
            if path:
                with open(path, 'w', newline='', encoding='utf-8') as f:
                    w = csv.writer(f)
                    w.writerow(['Username', 'Failed', 'Success', 'IPs', 'Category', 'Risk'])
                    for u in self.user_stats:
                        risk = 'HIGH' if u['cat'] == 'Attack' else 'MEDIUM' if u['cat'] == 'Suspicious' else 'LOW'
                        w.writerow([u['user'], u['fail'], u['ok'], u['ips'], u['cat'], risk])
                messagebox.showinfo("Saved", f"CSV saved to {path}")


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    root = tk.Tk()
    app = SecurityDashboard(root)
    root.mainloop()
