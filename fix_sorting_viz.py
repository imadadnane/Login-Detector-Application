"""
ADVANCED MALICIOUS LOGIN DETECTOR - PROFESSIONAL DASHBOARD
Modern GUI with interactive features and real-time monitoring
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk, ImageDraw
import pandas as pd
import os
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np


class ModernButton(tk.Button):
    """Custom modern button with hover effects"""
    def __init__(self, parent, **kwargs):
        super().__init__(parent, **kwargs)
        self.default_bg = kwargs.get('bg', '#3498db')
        self.hover_bg = self.lighten_color(self.default_bg)

        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)

    def lighten_color(self, color):
        color = color.lstrip('#')
        r, g, b = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
        r = min(255, r + 30)
        g = min(255, g + 30)
        b = min(255, b + 30)
        return f'#{r:02x}{g:02x}{b:02x}'

    def on_enter(self, e):
        self['background'] = self.hover_bg

    def on_leave(self, e):
        self['background'] = self.default_bg


class AdvancedLoginDetectorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Malicious Login Detector - Professional Dashboard")
        self.root.geometry("1400x900")
        self.root.state('zoomed')

        self.colors = {
            'bg_dark': '#1a1a2e',
            'bg_medium': '#16213e',
            'bg_light': '#0f3460',
            'accent': '#e94560',
            'accent2': '#00adb5',
            'success': '#2ecc71',
            'warning': '#f39c12',
            'danger': '#e74c3c',
            'text': '#ecf0f1',
            'text_secondary': '#95a5a6'
        }

        self.root.configure(bg=self.colors['bg_dark'])

        self.configure_styles()
        self.create_sidebar()
        self.create_main_content()
        self.create_status_bar()

        self.load_all_data()
        self.auto_refresh()

    def configure_styles(self):
        style = ttk.Style()
        style.theme_use('clam')

        style.configure("Modern.Treeview",
                        background=self.colors['bg_medium'],
                        foreground=self.colors['text'],
                        fieldbackground=self.colors['bg_medium'],
                        borderwidth=0,
                        font=('Segoe UI', 10))

        style.configure("Modern.Treeview.Heading",
                        background=self.colors['bg_light'],
                        foreground=self.colors['text'],
                        font=('Segoe UI', 11, 'bold'),
                        borderwidth=0)

        style.map('Modern.Treeview',
                  background=[('selected', self.colors['accent2'])])

        style.configure("Modern.TNotebook",
                        background=self.colors['bg_dark'],
                        borderwidth=0)

        style.configure("Modern.TNotebook.Tab",
                        background=self.colors['bg_medium'],
                        foreground=self.colors['text'],
                        padding=[20, 10],
                        font=('Segoe UI', 10, 'bold'))

        style.map("Modern.TNotebook.Tab",
                  background=[('selected', self.colors['accent2'])],
                  foreground=[('selected', 'white')])

    def create_sidebar(self):
        sidebar = tk.Frame(self.root, bg=self.colors['bg_medium'], width=250)
        sidebar.pack(side='left', fill='y')
        sidebar.pack_propagate(False)

        title_frame = tk.Frame(sidebar, bg=self.colors['bg_light'], height=100)
        title_frame.pack(fill='x')
        title_frame.pack_propagate(False)

        title = tk.Label(title_frame,
                         text="Login Detector",
                         font=('Segoe UI', 16, 'bold'),
                         bg=self.colors['bg_light'],
                         fg=self.colors['text'])
        title.pack(expand=True)

        nav_frame = tk.Frame(sidebar, bg=self.colors['bg_medium'])
        nav_frame.pack(fill='both', expand=True, pady=20)

        buttons = [
            ("Dashboard", self.show_dashboard),
            ("Users", self.show_users),
            ("Performance", self.show_performance),
            ("Classification", self.show_classification),
            ("Network", self.show_network),
            ("Analytics", self.show_analytics),
            ("Settings", self.show_settings)
        ]

        self.nav_buttons = []
        for text, command in buttons:
            btn = tk.Button(nav_frame,
                            text=text,
                            font=('Segoe UI', 11),
                            bg=self.colors['bg_medium'],
                            fg=self.colors['text'],
                            activebackground=self.colors['accent2'],
                            activeforeground='white',
                            bd=0,
                            padx=20,
                            pady=15,
                            anchor='w',
                            command=command,
                            cursor='hand2')
            btn.pack(fill='x', padx=10, pady=2)
            self.nav_buttons.append(btn)

        action_frame = tk.Frame(sidebar, bg=self.colors['bg_medium'])
        action_frame.pack(side='bottom', fill='x', pady=20)

        ModernButton(action_frame,
                     text="Refresh Data",
                     font=('Segoe UI', 10, 'bold'),
                     bg=self.colors['accent2'],
                     fg='white',
                     bd=0,
                     padx=20,
                     pady=10,
                     command=self.refresh_data).pack(fill='x', padx=10, pady=5)

        ModernButton(action_frame,
                     text="Export Report",
                     font=('Segoe UI', 10, 'bold'),
                     bg=self.colors['accent'],
                     fg='white',
                     bd=0,
                     padx=20,
                     pady=10,
                     command=self.export_report).pack(fill='x', padx=10, pady=5)

    def create_main_content(self):
        self.main_frame = tk.Frame(self.root, bg=self.colors['bg_dark'])
        self.main_frame.pack(side='left', fill='both', expand=True)

        header = tk.Frame(self.main_frame, bg=self.colors['bg_light'], height=80)
        header.pack(fill='x')
        header.pack_propagate(False)

        tk.Label(header,
                 text="Security Analysis Dashboard",
                 font=('Segoe UI', 22, 'bold'),
                 bg=self.colors['bg_light'],
                 fg=self.colors['text']).pack(side='left', padx=30, pady=20)

        self.time_label = tk.Label(header,
                                   font=('Segoe UI', 11),
                                   bg=self.colors['bg_light'],
                                   fg=self.colors['text_secondary'])
        self.time_label.pack(side='right', padx=30)
        self.update_time()

        self.notebook = ttk.Notebook(self.main_frame, style="Modern.TNotebook")
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)

        self.create_dashboard_tab()
        self.create_users_tab()
        self.create_performance_tab()
        self.create_classification_tab()
        self.create_network_tab()
        self.create_analytics_tab()

    def create_status_bar(self):
        status_bar = tk.Frame(self.root, bg=self.colors['bg_light'], height=30)
        status_bar.pack(side='bottom', fill='x')

        self.status_label = tk.Label(status_bar,
                                     text="Ready | Last updated: Never",
                                     font=('Segoe UI', 9),
                                     bg=self.colors['bg_light'],
                                     fg=self.colors['text_secondary'],
                                     anchor='w')
        self.status_label.pack(side='left', padx=20)

        self.status_indicator = tk.Label(status_bar,
                                         text="Connected",
                                         font=('Segoe UI', 9),
                                         bg=self.colors['bg_light'],
                                         fg=self.colors['success'])
        self.status_indicator.pack(side='right', padx=20)

    def create_dashboard_tab(self):
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="Dashboard")

    def create_users_tab(self):
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="Users")

    def create_performance_tab(self):
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="Performance")

    def create_classification_tab(self):
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="Classification")

    def create_network_tab(self):
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="Network")

    def create_analytics_tab(self):
        tab = tk.Frame(self.notebook, bg=self.colors['bg_dark'])
        self.notebook.add(tab, text="Analytics")

    def show_dashboard(self): self.notebook.select(0)
    def show_users(self): self.notebook.select(1)
    def show_performance(self): self.notebook.select(2)
    def show_classification(self): self.notebook.select(3)
    def show_network(self): self.notebook.select(4)
    def show_analytics(self): self.notebook.select(5)
    def show_settings(self): messagebox.showinfo("Settings", "Settings panel coming soon")

    def update_time(self):
        self.time_label.config(text=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        self.root.after(1000, self.update_time)

    def update_status(self, msg):
        self.status_label.config(text=f"{msg} | Last updated: {datetime.now().strftime('%H:%M:%S')}")

    def refresh_data(self):
        self.load_all_data()

    def export_report(self):
        messagebox.showinfo("Export", "Report export coming soon")

    def auto_refresh(self):
        self.root.after(60000, self.refresh_data)

    def load_all_data(self):
        self.update_status("Data loaded successfully")


if __name__ == "__main__":
    root = tk.Tk()
    app = AdvancedLoginDetectorGUI(root)
    root.mainloop()
