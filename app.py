# -*- coding: utf-8 -*-
"""
Created on Sun Apr 26 14:09:27 2026

@author: n tech
"""

# -*- coding: utf-8 -*-
"""
Created on Sun Apr 26 13:36:55 2026

@author: n tech
"""

"""
╔══════════════════════════════════════════════════════╗
║              ReviewLense                             ║
║     Customer Product Review Analyzer                 ║
║     Python + Tkinter + MySQL + MongoDB               ║
╠══════════════════════════════════════════════════════╣
║  Install:  pip install mysql-connector-python        ║
║            pip install pymongo                       ║
║            pip install matplotlib                    ║
╚══════════════════════════════════════════════════════╝
"""

import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from pymongo import MongoClient
from datetime import datetime
import hashlib
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.patches as mpatches
import numpy as np

# ─────────────────────────────────────────────────────────
#   CONFIG  –  change password to your MySQL password
# ─────────────────────────────────────────────────────────
MYSQL_CONFIG = {
    "host":     "localhost",
    "user":     "root",
    "password": "Hajira10",          # ← YOUR MySQL password here
    "database": "reviewlense_db"
}

# ─────────────────────────────────────────────────────────
#   THEME COLORS  — Professional Light Theme
# ─────────────────────────────────────────────────────────
BG_DARK      = "#f0f4f8"       # Page background (light cool grey)
BG_MID       = "#1e3a5f"       # Sidebar (deep navy — anchor colour)
BG_CARD      = "#ffffff"       # Cards (pure white)
BG_INPUT     = "#f5f7fa"       # Input fields (very light grey)
BG_HOVER     = "#163050"       # Sidebar hover (darker navy)
ACCENT       = "#1e6ef5"       # Primary blue
ACCENT_LIGHT = "#4d8ef8"       # Lighter blue (hover / secondary)
ACCENT_GREEN = "#10b981"       # Emerald green
ACCENT_RED   = "#ef4444"       # Vivid red
ACCENT_GOLD  = "#f59e0b"       # Amber / warning
ACCENT_TEAL  = "#06b6d4"       # Cyan-teal
ACCENT_PURPLE= "#7c3aed"       # Purple
ACCENT_PINK  = "#db2777"       # Pink / rose
TEXT_WHITE   = "#ffffff"
TEXT_LIGHT   = "#1e293b"       # Main body text (near-black on white)
TEXT_GRAY    = "#64748b"       # Secondary / muted text
BORDER       = "#e2e8f0"       # Card / input borders

# Sidebar text colours
NAV_ACTIVE_BG  = "#163050"     # Active nav item bg
NAV_ACTIVE_FG  = "#60a5fa"     # Active nav item text (bright sky-blue)
NAV_TEXT       = "#cbd5e1"     # Default nav text

# Chart colours
CHART_COLORS = ["#1e6ef5", "#10b981", "#f59e0b", "#ef4444", "#7c3aed", "#06b6d4", "#db2777"]

# ─────────────────────────────────────────────────────────
#   DATABASE HELPERS
# ─────────────────────────────────────────────────────────

def connect_mysql(silent=False):
    try:
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        return conn
    except mysql.connector.Error as e:
        if not silent:
            messagebox.showerror("MySQL Error",
                f"Cannot connect to MySQL!\n\n{e}\n\n"
                "1. Make sure MySQL is running\n"
                "2. Check your password in MYSQL_CONFIG\n"
                "3. Run sql_setup.sql first")
        return None

def connect_mongodb(silent=False):
    try:
        client = MongoClient("mongodb://localhost:27017/", serverSelectionTimeoutMS=3000)
        client.server_info()
        return client["reviewlense_db"]
    except Exception as e:
        if not silent:
            messagebox.showerror("MongoDB Error",
                f"Cannot connect to MongoDB!\n\n{e}\n\n"
                "1. Make sure MongoDB service is running\n"
                "2. Run mongo_setup.js first")
        return None

def sha256(text):
    return hashlib.sha256(text.encode()).hexdigest()


# ─────────────────────────────────────────────────────────
#   GLOBAL STYLE HELPERS
# ─────────────────────────────────────────────────────────

def apply_treeview_style():
    style = ttk.Style()
    style.theme_use("clam")
    style.configure("RL.Treeview",
                     background=BG_CARD, foreground=TEXT_LIGHT,
                     fieldbackground=BG_CARD, rowheight=34,
                     font=("Segoe UI", 9))
    style.configure("RL.Treeview.Heading",
                     background="#e8eef7", foreground="#1e3a5f",
                     font=("Segoe UI", 9, "bold"), relief="flat")
    style.map("RL.Treeview",
              background=[("selected", ACCENT)],
              foreground=[("selected", TEXT_WHITE)])

def make_table(parent, columns, widths):
    apply_treeview_style()
    wrap = tk.Frame(parent, bg=BG_CARD, highlightbackground=BORDER, highlightthickness=1)
    wrap.pack(fill=tk.BOTH, expand=True, padx=14, pady=6)
    tree = ttk.Treeview(wrap, columns=columns, show="headings", style="RL.Treeview")
    for col, w in zip(columns, widths):
        tree.heading(col, text=col)
        tree.column(col, width=w, anchor=tk.CENTER, minwidth=40)
    sb = ttk.Scrollbar(wrap, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=sb.set)
    tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    sb.pack(side=tk.RIGHT, fill=tk.Y)
    return tree

def styled_entry(parent, show=None, width=30):
    e = tk.Entry(parent, font=("Segoe UI", 10), bg=BG_INPUT, fg=TEXT_LIGHT,
                 insertbackground=TEXT_LIGHT, relief=tk.FLAT,
                 bd=0, highlightthickness=1,
                 highlightbackground=BORDER, highlightcolor=ACCENT,
                 width=width)
    if show:
        e.configure(show=show)
    return e

def styled_btn(parent, text, cmd, color=ACCENT, fg="white", padx=20, pady=9):
    return tk.Button(parent, text=text, command=cmd,
                     font=("Segoe UI", 10, "bold"),
                     bg=color, fg=fg, relief=tk.FLAT,
                     padx=padx, pady=pady, cursor="hand2",
                     activebackground=ACCENT_LIGHT, activeforeground="white",
                     bd=0)

def page_title(parent, text):
    row = tk.Frame(parent, bg=BG_DARK)
    row.pack(anchor=tk.W, pady=(18, 6), padx=20, fill=tk.X)
    tk.Frame(row, bg=ACCENT, width=5).pack(side=tk.LEFT, fill=tk.Y, padx=(0, 12))
    tk.Label(row, text=text, font=("Segoe UI", 15, "bold"),
             bg=BG_DARK, fg=TEXT_LIGHT).pack(side=tk.LEFT, anchor=tk.W)


# ─────────────────────────────────────────────────────────
#   LOGIN WINDOW
# ─────────────────────────────────────────────────────────

# ─────────────────────────────────────────────────────────
#   LOGIN WINDOW  —  Full-screen split panel
# ─────────────────────────────────────────────────────────

class LoginWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("ReviewLense — Admin Login")
        self.resizable(True, True)
        self.configure(bg=BG_DARK)
        self.logged_admin = None

        # Maximise to screen size
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        self.geometry(f"{sw}x{sh}+0+0")

        self.build()

    def build(self):
        # ── Outer split: left panel (brand) + right panel (form)
        outer = tk.Frame(self, bg=BG_DARK)
        outer.pack(fill=tk.BOTH, expand=True)

        # ── LEFT BRAND PANEL  (navy)
        left = tk.Frame(outer, bg="#1e3a5f")
        left.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        brand = tk.Frame(left, bg="#1e3a5f")
        brand.place(relx=0.5, rely=0.42, anchor=tk.CENTER)

        # Big icon
        tk.Label(brand, text="🔍", font=("Segoe UI Emoji", 72),
                 bg="#1e3a5f", fg="#60a5fa").pack(pady=(0, 12))
        tk.Label(brand, text="ReviewLense",
                 font=("Segoe UI", 36, "bold"), bg="#1e3a5f", fg="#ffffff").pack()
        tk.Label(brand, text="Customer Product Review Analyzer",
                 font=("Segoe UI", 13), bg="#1e3a5f", fg="#93c5fd").pack(pady=(6, 32))

        # Feature bullets
        features = [
            ("📊", "Live Analytics & Charts"),
            ("⭐", "Sentiment Detection"),
            ("📦", "Product & Review Management"),
            ("🔐", "Secure Admin Access"),
        ]
        for icon, feat in features:
            row = tk.Frame(brand, bg="#1e3a5f")
            row.pack(anchor=tk.W, pady=5)
            tk.Label(row, text=icon, font=("Segoe UI Emoji", 14),
                     bg="#1e3a5f", fg="#60a5fa").pack(side=tk.LEFT)
            tk.Label(row, text=f"  {feat}", font=("Segoe UI", 11),
                     bg="#1e3a5f", fg="#cbd5e1").pack(side=tk.LEFT)

        # Bottom tagline
        tk.Label(left, text="Python  ·  MySQL  ·  MongoDB  ·  Tkinter",
                 font=("Segoe UI", 9), bg="#1e3a5f", fg="#475569"
                 ).place(relx=0.5, rely=0.96, anchor=tk.CENTER)

        # Thin vertical divider line
        tk.Frame(outer, bg=BORDER, width=1).pack(side=tk.LEFT, fill=tk.Y)

        # ── RIGHT FORM PANEL  (light grey)
        right = tk.Frame(outer, bg=BG_DARK)
        right.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        form_wrap = tk.Frame(right, bg=BG_DARK)
        form_wrap.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        # Welcome text
        tk.Label(form_wrap, text="Welcome back 👋",
                 font=("Segoe UI", 28, "bold"), bg=BG_DARK, fg=TEXT_LIGHT).pack(anchor=tk.W)
        tk.Label(form_wrap, text="Sign in to your admin account",
                 font=("Segoe UI", 12), bg=BG_DARK, fg=TEXT_GRAY).pack(anchor=tk.W, pady=(4, 28))

        # ── Card
        card = tk.Frame(form_wrap, bg=BG_CARD, padx=44, pady=38,
                        highlightbackground=BORDER, highlightthickness=1)
        card.pack(fill=tk.X, ipadx=10)

        # Blue top bar on card
        tk.Frame(card, bg=ACCENT, height=4).pack(fill=tk.X, pady=(0, 22))

        # Username
        tk.Label(card, text="Username", font=("Segoe UI", 10, "bold"),
                 bg=BG_CARD, fg=TEXT_GRAY).pack(anchor=tk.W)
        self.username_e = styled_entry(card, width=38)
        self.username_e.pack(fill=tk.X, pady=(4, 16), ipady=9)

        # Password
        tk.Label(card, text="Password", font=("Segoe UI", 10, "bold"),
                 bg=BG_CARD, fg=TEXT_GRAY).pack(anchor=tk.W)
        self.password_e = styled_entry(card, show="•", width=38)
        self.password_e.pack(fill=tk.X, pady=(4, 24), ipady=9)

        # Login btn
        styled_btn(card, "  🔐  Sign In  ", self.do_login, pady=13,
                   color=ACCENT).pack(fill=tk.X)

        # Error label
        self.err_label = tk.Label(card, text="", font=("Segoe UI", 9),
                                   bg=BG_CARD, fg=ACCENT_RED)
        self.err_label.pack(pady=(10, 0))

        # Signup link
        link_frame = tk.Frame(form_wrap, bg=BG_DARK)
        link_frame.pack(pady=18)
        tk.Label(link_frame, text="New admin?", font=("Segoe UI", 10),
                 bg=BG_DARK, fg=TEXT_GRAY).pack(side=tk.LEFT)
        lnk = tk.Label(link_frame, text="  Create an Account →",
                        font=("Segoe UI", 10, "bold"), bg=BG_DARK,
                        fg=ACCENT, cursor="hand2")
        lnk.pack(side=tk.LEFT)
        lnk.bind("<Button-1>", lambda e: self.open_signup())

        # Default credentials hint
        hint = tk.Frame(form_wrap, bg="#eff6ff", padx=18, pady=12,
                        highlightbackground="#bfdbfe", highlightthickness=1)
        hint.pack(fill=tk.X, pady=(4, 0))
        tk.Label(hint, text="💡 Default Login: admin / admin123",
                 font=("Segoe UI", 9), bg="#eff6ff", fg="#1d4ed8").pack()

        self.username_e.focus()
        self.bind("<Return>", lambda e: self.do_login())

    def do_login(self):
        uname = self.username_e.get().strip()
        pw    = self.password_e.get().strip()
        if not uname or not pw:
            self.err_label.config(text="Please fill in all fields.")
            return

        conn = connect_mysql()
        if not conn:
            return
        cur = conn.cursor(dictionary=True)
        cur.execute(
            "SELECT * FROM admins WHERE username=%s AND password=%s",
            (uname, sha256(pw))
        )
        admin = cur.fetchone()

        if admin:
            # update last_login
            cur.execute("UPDATE admins SET last_login=NOW() WHERE admin_id=%s",
                        (admin["admin_id"],))
            conn.commit()
            conn.close()
            self.logged_admin = admin
            self.destroy()
        else:
            conn.close()
            self.err_label.config(text="❌ Invalid username or password.")
            self.password_e.delete(0, tk.END)

    def open_signup(self):
        SignupWindow(self)


# ─────────────────────────────────────────────────────────
#   SIGNUP WINDOW
# ─────────────────────────────────────────────────────────

class SignupWindow(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title("ReviewLense — Create Admin Account")
        self.geometry("500x620")
        self.resizable(False, False)
        self.configure(bg=BG_DARK)
        self.grab_set()

        # Center
        self.update_idletasks()
        x = (self.winfo_screenwidth()  // 2) - 250
        y = (self.winfo_screenheight() // 2) - 310
        self.geometry(f"500x620+{x}+{y}")

        self.build()

    def build(self):
        tk.Label(self, text="Create Admin Account",
                 font=("Segoe UI", 18, "bold"),
                 bg=BG_DARK, fg=TEXT_LIGHT).pack(pady=(32, 4))
        tk.Label(self, text="Fill in your details to register",
                 font=("Segoe UI", 10), bg=BG_DARK, fg=TEXT_GRAY).pack()

        card = tk.Frame(self, bg=BG_CARD, padx=36, pady=28,
                        highlightbackground=BORDER, highlightthickness=1)
        card.pack(padx=30, pady=18, fill=tk.X)

        tk.Frame(card, bg=ACCENT_GREEN, height=3).pack(fill=tk.X, pady=(0, 18))

        fields = [
            ("Full Name",        "fullname",  False),
            ("Username",         "username",  False),
            ("Email",            "email",     False),
            ("Password",         "password",  True),
            ("Confirm Password", "confirm",   True),
        ]
        self.entries = {}
        for label, key, is_pw in fields:
            tk.Label(card, text=label, font=("Segoe UI", 9, "bold"),
                     bg=BG_CARD, fg=TEXT_GRAY).pack(anchor=tk.W, pady=(8, 0))
            e = styled_entry(card, show="•" if is_pw else None, width=34)
            e.pack(fill=tk.X, ipady=8, pady=(3, 0))
            self.entries[key] = e

        self.err = tk.Label(card, text="", font=("Segoe UI", 9),
                            bg=BG_CARD, fg=ACCENT_RED)
        self.err.pack(pady=(12, 0))

        styled_btn(card, "  ✅  Create Account  ", self.do_signup,
                   color=ACCENT_GREEN, pady=11).pack(fill=tk.X, pady=(14, 0))

    def do_signup(self):
        v = {k: e.get().strip() for k, e in self.entries.items()}

        if not all(v.values()):
            self.err.config(text="All fields are required."); return
        if len(v["username"]) < 3:
            self.err.config(text="Username must be at least 3 characters."); return
        if len(v["password"]) < 6:
            self.err.config(text="Password must be at least 6 characters."); return
        if v["password"] != v["confirm"]:
            self.err.config(text="Passwords do not match."); return
        if "@" not in v["email"]:
            self.err.config(text="Enter a valid email."); return

        conn = connect_mysql()
        if not conn: return
        cur = conn.cursor()
        try:
            cur.execute(
                "INSERT INTO admins (fullname, username, email, password, role) VALUES (%s,%s,%s,%s,'admin')",
                (v["fullname"], v["username"], v["email"], sha256(v["password"]))
            )
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", f"Account created for {v['username']}!\nYou can now log in.", parent=self)
            self.destroy()
        except mysql.connector.IntegrityError as e:
            conn.close()
            if "username" in str(e):
                self.err.config(text="Username already taken.")
            elif "email" in str(e):
                self.err.config(text="Email already registered.")
            else:
                self.err.config(text="Error creating account.")


# ─────────────────────────────────────────────────────────
#   MAIN APP WINDOW
# ─────────────────────────────────────────────────────────

class ReviewLenseApp(tk.Tk):
    def __init__(self, admin):
        super().__init__()
        self.admin = admin
        self.title("ReviewLense")
        self.geometry("1160x740")
        self.minsize(960, 620)
        self.configure(bg=BG_DARK)
        self.resizable(True, True)

        self.update_idletasks()
        x = (self.winfo_screenwidth()  // 2) - 580
        y = (self.winfo_screenheight() // 2) - 370
        self.geometry(f"1160x740+{x}+{y}")

        self.pages      = {}
        self.nav_btns   = {}
        self._build_ui()

    # ── LAYOUT ──────────────────────────────────────────

    def _build_ui(self):
        # TOPBAR  — white bar with blue accent
        bar = tk.Frame(self, bg=BG_CARD, height=62,
                        highlightbackground=BORDER, highlightthickness=1)
        bar.pack(fill=tk.X)
        bar.pack_propagate(False)

        # Logo with colour accent
        logo_frame = tk.Frame(bar, bg=BG_CARD)
        logo_frame.pack(side=tk.LEFT, padx=20, pady=10)
        tk.Label(logo_frame, text="🔍", font=("Segoe UI Emoji", 18),
                 bg=BG_CARD, fg=ACCENT).pack(side=tk.LEFT)
        tk.Label(logo_frame, text=" Review", font=("Segoe UI", 17, "bold"),
                 bg=BG_CARD, fg=TEXT_LIGHT).pack(side=tk.LEFT)
        tk.Label(logo_frame, text="Lense", font=("Segoe UI", 17, "bold"),
                 bg=BG_CARD, fg=ACCENT).pack(side=tk.LEFT)

        admin_info = tk.Frame(bar, bg=BG_CARD)
        admin_info.pack(side=tk.RIGHT, padx=18)
        role_color = ACCENT_GOLD if self.admin["role"] == "superadmin" else ACCENT_TEAL
        tk.Label(admin_info, text=f"  {self.admin['role'].upper()}  ",
                 font=("Segoe UI", 8, "bold"), bg=role_color, fg=TEXT_WHITE
                 ).pack(side=tk.RIGHT, pady=4, padx=(6, 0))
        tk.Label(admin_info, text=f"👤 {self.admin['fullname']}",
                 font=("Segoe UI", 10), bg=BG_CARD, fg=TEXT_LIGHT
                 ).pack(side=tk.RIGHT)

        styled_btn(bar, "Logout", self._logout, color="#fee2e2", fg=ACCENT_RED,
                   padx=14, pady=7).pack(side=tk.RIGHT, padx=8, pady=12)

        tk.Frame(self, bg=BORDER, height=1).pack(fill=tk.X)

        # BODY
        body = tk.Frame(self, bg=BG_DARK)
        body.pack(fill=tk.BOTH, expand=True)

        # LEFT NAV
        nav = tk.Frame(body, bg=BG_MID, width=215)
        nav.pack(fill=tk.Y, side=tk.LEFT)
        nav.pack_propagate(False)

        # Nav header
        nav_header = tk.Frame(nav, bg="#163050", pady=14)
        nav_header.pack(fill=tk.X)
        tk.Label(nav_header, text="MAIN MENU", font=("Segoe UI", 8, "bold"),
                 bg="#163050", fg="#60a5fa").pack(padx=18, anchor=tk.W)

        nav_items = [
            ("🏠  Dashboard",      "dashboard",   ACCENT_LIGHT),
            ("📦  Products",       "products",    ACCENT_GOLD),
            ("➕  Add Product",    "add_product", ACCENT_GREEN),
            ("👥  Users",          "users",       ACCENT_TEAL),
            ("➕  Add User",       "add_user",    "#38bdf8"),
            ("⭐  Reviews",        "reviews",     ACCENT_GOLD),
            ("✍️  Add Review",     "add_review",  ACCENT_PURPLE),
            ("📊  Analytics",      "analytics",   ACCENT_PINK),
            ("🔧  Manage Admins",  "admins",      ACCENT_RED),
        ]

        # Divider
        tk.Frame(nav, bg=BORDER, height=1).pack(fill=tk.X)

        self.content = tk.Frame(body, bg=BG_DARK)
        self.content.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)

        for label, key, icon_color in nav_items:
            btn = tk.Button(nav, text=label, anchor=tk.W,
                            font=("Segoe UI", 10), bg=BG_MID, fg=NAV_TEXT,
                            bd=0, padx=18, pady=12, cursor="hand2",
                            activebackground=NAV_ACTIVE_BG, activeforeground=NAV_ACTIVE_FG,
                            command=lambda k=key: self.show_page(k))
            btn.pack(fill=tk.X)
            self.nav_btns[key] = btn

        # BUILD PAGES
        self.pages["dashboard"]   = DashboardPage(self.content, self)
        self.pages["products"]    = ProductsPage(self.content, self)
        self.pages["add_product"] = AddProductPage(self.content, self)
        self.pages["users"]       = UsersPage(self.content, self)
        self.pages["add_user"]    = AddUserPage(self.content, self)
        self.pages["reviews"]     = ReviewsPage(self.content, self)
        self.pages["add_review"]  = AddReviewPage(self.content, self)
        self.pages["analytics"]   = AnalyticsPage(self.content, self)
        self.pages["admins"]      = AdminsPage(self.content, self)

        self.show_page("dashboard")

    def show_page(self, key):
        for k, f in self.pages.items():
            f.pack_forget()
            self.nav_btns[k].configure(bg=BG_MID, fg=NAV_TEXT)
        self.pages[key].pack(fill=tk.BOTH, expand=True)
        self.nav_btns[key].configure(bg=NAV_ACTIVE_BG, fg=NAV_ACTIVE_FG)
        self.pages[key].refresh()

    def _logout(self):
        if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
            self.destroy()
            _launch_login()


# ─────────────────────────────────────────────────────────
#   BASE PAGE
# ─────────────────────────────────────────────────────────

class BasePage(tk.Frame):
    def __init__(self, parent, app):
        super().__init__(parent, bg=BG_DARK)
        self.app = app

    def refresh(self): pass


# ─────────────────────────────────────────────────────────
#   DASHBOARD PAGE
# ─────────────────────────────────────────────────────────

class DashboardPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        page_title(self, "📊 Dashboard Overview")

        self.stats_row = tk.Frame(self, bg=BG_DARK)
        self.stats_row.pack(fill=tk.X, padx=16, pady=(0, 10))

        tk.Label(self, text="Recent Reviews",
                 font=("Segoe UI", 11, "bold"), bg=BG_DARK, fg=TEXT_LIGHT
                 ).pack(anchor=tk.W, padx=20, pady=(6, 0))

        cols   = ("Product", "User", "Rating", "Sentiment", "Comment Preview", "Date")
        widths = (180, 110, 75, 90, 300, 120)
        self.tree = make_table(self, cols, widths)

    def refresh(self):
        for w in self.stats_row.winfo_children():
            w.destroy()

        conn     = connect_mysql(silent=True)
        mongo_db = connect_mongodb(silent=True)

        n_users = n_products = n_admins = 0
        n_reviews = avg_rating = 0

        if conn:
            cur = conn.cursor()
            cur.execute("SELECT COUNT(*) FROM users");    n_users    = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM products"); n_products = cur.fetchone()[0]
            cur.execute("SELECT COUNT(*) FROM admins");   n_admins   = cur.fetchone()[0]
            conn.close()

        if mongo_db is not None:
            n_reviews = mongo_db.reviews.count_documents({})
            res = list(mongo_db.reviews.aggregate(
                [{"$group": {"_id": None, "avg": {"$avg": "$rating"}}}]))
            avg_rating = round(res[0]["avg"], 1) if res else 0

        stats = [
            ("👥 Users",       str(n_users),       ACCENT,        "#eff6ff", "#dbeafe"),
            ("📦 Products",    str(n_products),    ACCENT_GOLD,   "#fffbeb", "#fde68a"),
            ("⭐ Reviews",     str(n_reviews),     ACCENT_GREEN,  "#f0fdf4", "#bbf7d0"),
            ("📈 Avg Rating",  f"{avg_rating}/5",  ACCENT_PINK,   "#fdf2f8", "#fbcfe8"),
            ("🔧 Admins",      str(n_admins),      ACCENT_TEAL,   "#ecfeff", "#a5f3fc"),
        ]
        for title, val, clr, bg_card, border_clr in stats:
            c = tk.Frame(self.stats_row, bg=bg_card, padx=20, pady=16,
                         highlightbackground=border_clr, highlightthickness=1)
            c.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=5)
            tk.Frame(c, bg=clr, height=4).pack(fill=tk.X, pady=(0, 10))
            tk.Label(c, text=val,   font=("Segoe UI", 28, "bold"), bg=bg_card, fg=clr).pack()
            tk.Label(c, text=title, font=("Segoe UI", 10),          bg=bg_card, fg=TEXT_GRAY).pack(pady=(4, 0))

        for r in self.tree.get_children():
            self.tree.delete(r)
        if mongo_db is not None:
            for rev in mongo_db.reviews.find().sort("date", -1).limit(12):
                stars = "★" * rev.get("rating", 0)
                d = rev.get("date")
                dstr = d.strftime("%Y-%m-%d") if isinstance(d, datetime) else str(d)
                cmt  = rev.get("comment", "")
                self.tree.insert("", tk.END, values=(
                    rev.get("product_name", ""),
                    rev.get("username", ""),
                    stars,
                    rev.get("sentiment", "").upper(),
                    cmt[:55] + "…" if len(cmt) > 55 else cmt,
                    dstr
                ))


# ─────────────────────────────────────────────────────────
#   PRODUCTS PAGE
# ─────────────────────────────────────────────────────────

class ProductsPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        page_title(self, "📦 Products  (MySQL)")
        cols   = ("ID", "Product Name", "Category", "Brand", "Price (PKR)", "Added On")
        widths = (50, 220, 130, 120, 120, 150)
        self.tree = make_table(self, cols, widths)

    def refresh(self):
        for r in self.tree.get_children(): self.tree.delete(r)
        conn = connect_mysql()
        if not conn: return
        cur = conn.cursor()
        cur.execute("SELECT product_id,product_name,category,brand,price,added_at FROM products")
        for row in cur.fetchall():
            self.tree.insert("", tk.END, values=row)
        conn.close()


# ─────────────────────────────────────────────────────────
#   ADD PRODUCT PAGE
# ─────────────────────────────────────────────────────────

class AddProductPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        page_title(self, "➕ Add New Product")

        outer = tk.Frame(self, bg=BG_DARK)
        outer.pack(fill=tk.BOTH, expand=True, padx=30, pady=6)

        card = tk.Frame(outer, bg=BG_CARD, padx=36, pady=28)
        card.pack(fill=tk.X)

        # Coloured top bar on card
        tk.Frame(card, bg=ACCENT_GREEN, height=3).pack(fill=tk.X, pady=(0, 16))

        tk.Label(card, text="Add a new product to the catalog. It will instantly appear in Add Review.",
                 font=("Segoe UI", 9), bg=BG_CARD, fg=TEXT_GRAY).pack(anchor=tk.W, pady=(0, 14))

        fields = [
            ("Product Name *",  "product_name"),
            ("Category *",      "category"),
            ("Brand *",         "brand"),
            ("Price (PKR)",     "price"),
        ]

        self.entries = {}
        for label, key in fields:
            row = tk.Frame(card, bg=BG_CARD)
            row.pack(fill=tk.X, pady=6)
            tk.Label(row, text=label, font=("Segoe UI", 9, "bold"),
                     bg=BG_CARD, fg=TEXT_GRAY, width=16, anchor=tk.W).pack(side=tk.LEFT)
            e = styled_entry(row, width=36)
            e.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=7)
            self.entries[key] = e

        self.status = tk.Label(card, text="", font=("Segoe UI", 9),
                               bg=BG_CARD, fg=ACCENT_GREEN)
        self.status.pack(pady=(14, 4))

        btn_row = tk.Frame(card, bg=BG_CARD)
        btn_row.pack(fill=tk.X)
        styled_btn(btn_row, "  ➕ Add Product  ", self._submit,
                   color=ACCENT_GREEN, pady=10).pack(side=tk.LEFT)
        styled_btn(btn_row, "  Clear  ", self._clear,
                   color=BG_INPUT, fg=TEXT_GRAY).pack(side=tk.LEFT, padx=10)

        # Recent products mini-table
        tk.Label(outer, text="Recently Added Products",
                 font=("Segoe UI", 11, "bold"), bg=BG_DARK, fg=TEXT_WHITE
                 ).pack(anchor=tk.W, pady=(20, 4))
        cols   = ("ID", "Product Name", "Category", "Brand", "Price (PKR)", "Added On")
        widths = (50, 220, 130, 110, 110, 150)
        self.tree = make_table(outer, cols, widths)

    def refresh(self):
        for r in self.tree.get_children(): self.tree.delete(r)
        conn = connect_mysql(silent=True)
        if not conn: return
        cur = conn.cursor()
        cur.execute(
            "SELECT product_id,product_name,category,brand,price,added_at "
            "FROM products ORDER BY added_at DESC LIMIT 8"
        )
        for row in cur.fetchall():
            self.tree.insert("", tk.END, values=row)
        conn.close()

    def _clear(self):
        for e in self.entries.values(): e.delete(0, tk.END)
        self.status.config(text="")

    def _submit(self):
        v = {k: e.get().strip() for k, e in self.entries.items()}

        if not v["product_name"] or not v["category"] or not v["brand"]:
            self.status.config(
                text="❌ Product Name, Category and Brand are required.", fg=ACCENT_RED)
            return

        price = None
        if v["price"]:
            try:
                price = float(v["price"])
                if price < 0:
                    raise ValueError
            except ValueError:
                self.status.config(
                    text="❌ Price must be a valid positive number.", fg=ACCENT_RED)
                return

        conn = connect_mysql()
        if not conn: return
        cur = conn.cursor()
        try:
            cur.execute(
                "INSERT INTO products (product_name, category, brand, price) "
                "VALUES (%s, %s, %s, %s)",
                (v["product_name"], v["category"], v["brand"], price)
            )
            conn.commit()
            conn.close()
            self.status.config(
                text=f"✅ Product '{v['product_name']}' added successfully!", fg=ACCENT_GREEN)
            self._clear()
            self.refresh()
        except mysql.connector.Error as ex:
            conn.close()
            self.status.config(text=f"❌ Database error: {ex}", fg=ACCENT_RED)


# ─────────────────────────────────────────────────────────
#   USERS PAGE
# ─────────────────────────────────────────────────────────

class UsersPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        page_title(self, "👥 Users  (MySQL)")
        cols   = ("ID", "Username", "Full Name", "Email", "Phone", "City", "Joined")
        widths = (50, 120, 150, 200, 120, 100, 130)
        self.tree = make_table(self, cols, widths)

    def refresh(self):
        for r in self.tree.get_children(): self.tree.delete(r)
        conn = connect_mysql()
        if not conn: return
        cur = conn.cursor()
        cur.execute("SELECT user_id,username,fullname,email,phone,city,created_at FROM users")
        for row in cur.fetchall():
            self.tree.insert("", tk.END, values=row)
        conn.close()


# ─────────────────────────────────────────────────────────
#   ADD USER PAGE
# ─────────────────────────────────────────────────────────

class AddUserPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        page_title(self, "➕ Add New User")

        outer = tk.Frame(self, bg=BG_DARK)
        outer.pack(fill=tk.BOTH, expand=True, padx=30, pady=6)

        card = tk.Frame(outer, bg=BG_CARD, padx=36, pady=28)
        card.pack(fill=tk.X)

        tk.Label(card, text="Register a new user so they can submit reviews.",
                 font=("Segoe UI", 9), bg=BG_CARD, fg=TEXT_GRAY).pack(anchor=tk.W, pady=(0, 16))

        fields = [
            ("Full Name *",  "fullname"),
            ("Username *",   "username"),
            ("Email *",      "email"),
            ("Phone",        "phone"),
            ("City",         "city"),
        ]

        self.entries = {}
        for label, key in fields:
            row = tk.Frame(card, bg=BG_CARD)
            row.pack(fill=tk.X, pady=5)
            tk.Label(row, text=label, font=("Segoe UI", 9, "bold"),
                     bg=BG_CARD, fg=TEXT_GRAY, width=14, anchor=tk.W).pack(side=tk.LEFT)
            e = styled_entry(row, width=36)
            e.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=6)
            self.entries[key] = e

        self.status = tk.Label(card, text="", font=("Segoe UI", 9),
                               bg=BG_CARD, fg=ACCENT_GREEN)
        self.status.pack(pady=(12, 4))

        btn_row = tk.Frame(card, bg=BG_CARD)
        btn_row.pack(fill=tk.X)
        styled_btn(btn_row, "  Add User  ", self._submit).pack(side=tk.LEFT)
        styled_btn(btn_row, "  Clear  ",   self._clear, color=BG_INPUT, fg=TEXT_GRAY).pack(side=tk.LEFT, padx=10)

        # Recent users mini-table
        tk.Label(outer, text="Recently Added Users", font=("Segoe UI", 11, "bold"),
                 bg=BG_DARK, fg=TEXT_WHITE).pack(anchor=tk.W, pady=(18, 4))
        cols   = ("ID", "Username", "Full Name", "Email", "City", "Joined")
        widths = (50, 130, 160, 220, 110, 130)
        self.tree = make_table(outer, cols, widths)

    def refresh(self):
        for r in self.tree.get_children(): self.tree.delete(r)
        conn = connect_mysql(silent=True)
        if not conn: return
        cur = conn.cursor()
        cur.execute("SELECT user_id,username,fullname,email,city,created_at FROM users ORDER BY created_at DESC LIMIT 8")
        for row in cur.fetchall():
            self.tree.insert("", tk.END, values=row)
        conn.close()

    def _clear(self):
        for e in self.entries.values(): e.delete(0, tk.END)
        self.status.config(text="")

    def _submit(self):
        v = {k: e.get().strip() for k, e in self.entries.items()}

        if not v["fullname"] or not v["username"] or not v["email"]:
            self.status.config(text="❌ Full Name, Username and Email are required.", fg=ACCENT_RED)
            return
        if "@" not in v["email"]:
            self.status.config(text="❌ Enter a valid email address.", fg=ACCENT_RED)
            return
        if len(v["username"]) < 3:
            self.status.config(text="❌ Username must be at least 3 characters.", fg=ACCENT_RED)
            return

        conn = connect_mysql()
        if not conn: return
        cur = conn.cursor()
        try:
            cur.execute(
                "INSERT INTO users (username, fullname, email, phone, city) VALUES (%s,%s,%s,%s,%s)",
                (v["username"], v["fullname"], v["email"],
                 v["phone"] or None, v["city"] or None)
            )
            conn.commit()
            conn.close()
            self.status.config(text=f"✅ User '{v['username']}' added successfully!", fg=ACCENT_GREEN)
            self._clear()
            self.refresh()
        except mysql.connector.IntegrityError as ex:
            conn.close()
            if "username" in str(ex):
                self.status.config(text="❌ Username already exists.", fg=ACCENT_RED)
            elif "email" in str(ex):
                self.status.config(text="❌ Email already registered.", fg=ACCENT_RED)
            else:
                self.status.config(text="❌ Error adding user.", fg=ACCENT_RED)


# ─────────────────────────────────────────────────────────
#   REVIEWS PAGE
# ─────────────────────────────────────────────────────────

class ReviewsPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        page_title(self, "⭐ All Reviews  (MongoDB)")

        fbar = tk.Frame(self, bg=BG_DARK)
        fbar.pack(fill=tk.X, padx=20, pady=(0, 4))

        tk.Label(fbar, text="Filter by Rating:", font=("Segoe UI", 9),
                 bg=BG_DARK, fg=TEXT_GRAY).pack(side=tk.LEFT)
        self.filter_var = tk.StringVar(value="All")
        cb = ttk.Combobox(fbar, textvariable=self.filter_var,
                          values=["All", "5★", "4★", "3★", "2★", "1★"],
                          state="readonly", width=9)
        cb.pack(side=tk.LEFT, padx=8)
        cb.bind("<<ComboboxSelected>>", lambda e: self.refresh())

        cols   = ("Product", "User", "Rating", "Sentiment", "Comment", "Date")
        widths = (180, 110, 70, 95, 300, 120)
        self.tree = make_table(self, cols, widths)

    def refresh(self):
        for r in self.tree.get_children(): self.tree.delete(r)
        mongo_db = connect_mongodb()
        if mongo_db is None: return

        q = {}
        v = self.filter_var.get()
        if v != "All": q["rating"] = int(v[0])

        for rev in mongo_db.reviews.find(q).sort("date", -1):
            stars = "★" * rev.get("rating", 0)
            d = rev.get("date")
            dstr = d.strftime("%Y-%m-%d") if isinstance(d, datetime) else str(d)
            self.tree.insert("", tk.END, values=(
                rev.get("product_name", ""),
                rev.get("username", ""),
                stars,
                rev.get("sentiment", "").upper(),
                rev.get("comment", ""),
                dstr
            ))


# ─────────────────────────────────────────────────────────
#   ADD REVIEW PAGE
# ─────────────────────────────────────────────────────────

class AddReviewPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        page_title(self, "✍️ Add a New Review")

        card = tk.Frame(self, bg=BG_CARD, padx=34, pady=26)
        card.pack(padx=30, pady=4, fill=tk.X)

        def field(lbl, widget_fn):
            row = tk.Frame(card, bg=BG_CARD)
            row.pack(fill=tk.X, pady=5)
            tk.Label(row, text=lbl, font=("Segoe UI", 9, "bold"),
                     bg=BG_CARD, fg=TEXT_GRAY, width=16, anchor=tk.W).pack(side=tk.LEFT)
            w = widget_fn(row)
            w.pack(side=tk.LEFT, fill=tk.X, expand=True)
            return w

        self.product_var = tk.StringVar()
        self.product_map = {}
        self.product_cb  = field("Product:", lambda p: ttk.Combobox(p, textvariable=self.product_var, state="readonly"))

        self.user_var = tk.StringVar()
        self.user_map = {}
        self.user_cb  = field("User:", lambda p: ttk.Combobox(p, textvariable=self.user_var, state="readonly"))

        # Rating
        self.rating_var = tk.IntVar(value=5)
        rrow = tk.Frame(card, bg=BG_CARD); rrow.pack(fill=tk.X, pady=5)
        tk.Label(rrow, text="Rating:", font=("Segoe UI", 9, "bold"),
                 bg=BG_CARD, fg=TEXT_GRAY, width=16, anchor=tk.W).pack(side=tk.LEFT)
        for i in range(1, 6):
            tk.Radiobutton(rrow, text=f"{i}★", variable=self.rating_var, value=i,
                           bg=BG_CARD, fg=ACCENT_GOLD, selectcolor=BG_INPUT,
                           activebackground=BG_CARD, font=("Segoe UI", 11)
                           ).pack(side=tk.LEFT, padx=5)

        # Comment
        crow = tk.Frame(card, bg=BG_CARD); crow.pack(fill=tk.X, pady=5)
        tk.Label(crow, text="Comment:", font=("Segoe UI", 9, "bold"),
                 bg=BG_CARD, fg=TEXT_GRAY, width=16, anchor=tk.W).pack(side=tk.LEFT, anchor=tk.N)
        self.comment_box = tk.Text(crow, height=4, font=("Segoe UI", 10),
                                    bg=BG_INPUT, fg=TEXT_WHITE, insertbackground=TEXT_WHITE,
                                    relief=tk.FLAT, padx=8, pady=6)
        self.comment_box.pack(side=tk.LEFT, fill=tk.X, expand=True)

        self.sent_label = tk.Label(card, text="", font=("Segoe UI", 9),
                                    bg=BG_CARD, fg=TEXT_GRAY)
        self.sent_label.pack(anchor=tk.W, pady=(6, 0))

        styled_btn(card, "  Submit Review  ", self._submit, pady=10).pack(pady=(12, 0))

    def refresh(self):
        conn = connect_mysql(silent=True)
        if not conn: return
        cur = conn.cursor()
        cur.execute("SELECT product_id, product_name FROM products")
        prods = cur.fetchall()
        cur.execute("SELECT user_id, username FROM users")
        users = cur.fetchall()
        conn.close()

        self.product_map = {p[1]: p[0] for p in prods}
        self.user_map    = {u[1]: u[0] for u in users}
        self.product_cb["values"] = list(self.product_map.keys())
        self.user_cb["values"]    = list(self.user_map.keys())
        if prods: self.product_var.set(prods[0][1])
        if users: self.user_var.set(users[0][1])

    def _submit(self):
        pname   = self.product_var.get()
        uname   = self.user_var.get()
        rating  = self.rating_var.get()
        comment = self.comment_box.get("1.0", tk.END).strip()

        if not comment:
            messagebox.showwarning("Missing", "Please write a comment!")
            return

        pos = ["good","great","amazing","love","excellent","best",
               "fantastic","outstanding","worth","happy","comfortable","nice"]
        neg = ["bad","terrible","worst","hate","awful","disappointed",
               "poor","useless","waste","horrible","broken","overheats"]
        cl = comment.lower()
        if rating >= 4 or any(w in cl for w in pos):
            sentiment = "positive"
        elif rating <= 2 or any(w in cl for w in neg):
            sentiment = "negative"
        else:
            sentiment = "neutral"

        mongo_db = connect_mongodb()
        if mongo_db is None: return

        mongo_db.reviews.insert_one({
            "product_id":   self.product_map.get(pname),
            "product_name": pname,
            "user_id":      self.user_map.get(uname),
            "username":     uname,
            "rating":       rating,
            "comment":      comment,
            "sentiment":    sentiment,
            "date":         datetime.now()
        })

        self.comment_box.delete("1.0", tk.END)
        scolor = ACCENT_GREEN if sentiment == "positive" else (ACCENT_RED if sentiment == "negative" else ACCENT_GOLD)
        self.sent_label.config(text=f"✅ Submitted! Detected sentiment: {sentiment.upper()}", fg=scolor)


# ─────────────────────────────────────────────────────────
#   ANALYTICS PAGE  (with Charts)
# ─────────────────────────────────────────────────────────

class AnalyticsPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        page_title(self, "📊 Analytics  (MongoDB Aggregation + Charts)")

        # Tab strip
        tab_frame = tk.Frame(self, bg=BG_DARK)
        tab_frame.pack(fill=tk.X, padx=16, pady=(0, 8))

        self.active_tab = tk.StringVar(value="table")
        tabs = [("📋 Summary Table", "table"),
                ("📊 Avg Ratings Bar", "bar"),
                ("🥧 Sentiment Pie",   "pie"),
                ("📈 Reviews Trend",   "trend")]

        self.tab_btns = {}
        tab_colors = {"table": ACCENT, "bar": ACCENT_GOLD, "pie": ACCENT_GREEN, "trend": ACCENT_PINK}
        for lbl, key in tabs:
            b = tk.Button(tab_frame, text=lbl, font=("Segoe UI", 9, "bold"),
                          bg=BG_CARD, fg=TEXT_GRAY, relief=tk.FLAT,
                          padx=14, pady=8, cursor="hand2",
                          command=lambda k=key: self._switch_tab(k))
            b.pack(side=tk.LEFT, padx=3)
            self.tab_btns[key] = b
            b._tab_color = tab_colors.get(key, ACCENT)

        self.views = {}

        # TABLE VIEW
        tv = tk.Frame(self, bg=BG_DARK)
        cols   = ("Product","Reviews","Avg Rating","Positive","Negative","Neutral","Verdict")
        widths = (200, 80, 100, 85, 85, 75, 115)
        self.summary_tree = make_table(tv, cols, widths)
        self.views["table"] = tv

        # BAR CHART VIEW
        bv = tk.Frame(self, bg=BG_DARK)
        self.bar_frame = bv
        self.views["bar"] = bv

        # PIE CHART VIEW
        pv = tk.Frame(self, bg=BG_DARK)
        self.pie_frame = pv
        self.views["pie"] = pv

        # TREND VIEW
        trv = tk.Frame(self, bg=BG_DARK)
        self.trend_frame = trv
        self.views["trend"] = trv

        self._switch_tab("table")

    def _switch_tab(self, key):
        for k, f in self.views.items():
            f.pack_forget()
            self.tab_btns[k].configure(bg=BG_CARD, fg=TEXT_GRAY)
        self.views[key].pack(fill=tk.BOTH, expand=True)
        clr = getattr(self.tab_btns[key], "_tab_color", ACCENT)
        self.tab_btns[key].configure(bg=clr, fg=TEXT_WHITE)
        self.active_tab.set(key)
        self._render_tab(key)

    def refresh(self):
        self._render_tab(self.active_tab.get())

    def _get_aggregated(self):
        mongo_db = connect_mongodb(silent=True)
        if mongo_db is None: return []
        pipeline = [
            {"$group": {
                "_id":      "$product_name",
                "total":    {"$sum": 1},
                "avg":      {"$avg": "$rating"},
                "positive": {"$sum": {"$cond": [{"$eq": ["$sentiment","positive"]}, 1, 0]}},
                "negative": {"$sum": {"$cond": [{"$eq": ["$sentiment","negative"]}, 1, 0]}},
                "neutral":  {"$sum": {"$cond": [{"$eq": ["$sentiment","neutral"]},  1, 0]}},
            }},
            {"$sort": {"avg": -1}}
        ]
        return list(mongo_db.reviews.aggregate(pipeline))

    def _clear_chart(self, frame):
        for w in frame.winfo_children(): w.destroy()

    def _embed_fig(self, fig, frame):
        canvas = FigureCanvasTkAgg(fig, master=frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        plt.close(fig)

    def _render_tab(self, key):
        if key == "table":
            for r in self.summary_tree.get_children():
                self.summary_tree.delete(r)
            for doc in self._get_aggregated():
                avg = round(doc["avg"], 1)
                stars = "★"*int(avg) + "☆"*(5-int(avg))
                verdict = "✅ Excellent" if avg >= 4 else ("🟡 Average" if avg >= 3 else "❌ Poor")
                self.summary_tree.insert("", tk.END, values=(
                    doc["_id"], doc["total"], f"{avg} {stars}",
                    doc["positive"], doc["negative"], doc["neutral"], verdict
                ))

        elif key == "bar":
            self._clear_chart(self.bar_frame)
            data = self._get_aggregated()
            if not data:
                tk.Label(self.bar_frame, text="No data yet.", bg=BG_DARK, fg=TEXT_GRAY).pack(pady=40)
                return
            names = [d["_id"] for d in data]
            avgs  = [round(d["avg"], 2) for d in data]
            short = [n[:18]+"…" if len(n)>18 else n for n in names]

            fig, ax = plt.subplots(figsize=(9, 4.5))
            fig.patch.set_facecolor("#ffffff")
            ax.set_facecolor("#f8faff")

            bars = ax.barh(short, avgs, color=CHART_COLORS[:len(avgs)], height=0.55)
            ax.set_xlim(0, 5.5)
            ax.set_xlabel("Average Rating", color="#334155", fontsize=9)
            ax.set_title("Average Rating per Product", color="#1e293b", fontsize=11, pad=12)
            ax.tick_params(colors="#334155", labelsize=8)
            for spine in ax.spines.values(): spine.set_edgecolor("#e2e8f0")
            ax.set_axisbelow(True)
            ax.xaxis.grid(True, color="#e2e8f0", linewidth=0.8)

            for bar, val in zip(bars, avgs):
                ax.text(bar.get_width() + 0.08, bar.get_y() + bar.get_height()/2,
                        f"{val}", va="center", ha="left", color="#1e293b", fontsize=8)

            fig.tight_layout()
            self._embed_fig(fig, self.bar_frame)

        elif key == "pie":
            self._clear_chart(self.pie_frame)
            mongo_db = connect_mongodb(silent=True)
            if mongo_db is None: return

            total_pos = mongo_db.reviews.count_documents({"sentiment": "positive"})
            total_neg = mongo_db.reviews.count_documents({"sentiment": "negative"})
            total_neu = mongo_db.reviews.count_documents({"sentiment": "neutral"})

            vals   = [total_pos, total_neg, total_neu]
            labels = [f"Positive\n({total_pos})", f"Negative\n({total_neg})", f"Neutral\n({total_neu})"]
            colors = [ACCENT_GREEN, ACCENT_RED, ACCENT_GOLD]

            fig, ax = plt.subplots(figsize=(6, 4.5))
            fig.patch.set_facecolor("#ffffff")
            ax.set_facecolor("#ffffff")

            wedges, texts, autotexts = ax.pie(
                vals, labels=labels, colors=colors,
                autopct="%1.1f%%", startangle=140,
                textprops={"color": "#334155", "fontsize": 9},
                wedgeprops={"linewidth": 2, "edgecolor": "#ffffff"}
            )
            for at in autotexts: at.set_color("#ffffff"); at.set_fontsize(8)
            ax.set_title("Overall Sentiment Distribution", color="#1e293b", fontsize=11, pad=14)

            fig.tight_layout()
            self._embed_fig(fig, self.pie_frame)

        elif key == "trend":
            self._clear_chart(self.trend_frame)
            mongo_db = connect_mongodb(silent=True)
            if mongo_db is None: return

            reviews = list(mongo_db.reviews.find({}, {"date": 1, "rating": 1}))
            if not reviews:
                tk.Label(self.trend_frame, text="No data yet.", bg=BG_DARK, fg=TEXT_GRAY).pack(pady=40)
                return

            monthly = {}
            for r in reviews:
                d = r.get("date")
                if isinstance(d, datetime):
                    key = d.strftime("%b %Y")
                    monthly.setdefault(key, []).append(r.get("rating", 0))

            if not monthly:
                tk.Label(self.trend_frame, text="No date data.", bg=BG_DARK, fg=TEXT_GRAY).pack(pady=40)
                return

            sorted_keys = sorted(monthly.keys(), key=lambda x: datetime.strptime(x, "%b %Y"))
            avg_per_month = [round(sum(monthly[k])/len(monthly[k]), 2) for k in sorted_keys]
            counts = [len(monthly[k]) for k in sorted_keys]

            fig, ax1 = plt.subplots(figsize=(9, 4.5))
            fig.patch.set_facecolor("#ffffff")
            ax1.set_facecolor("#f8faff")

            x = np.arange(len(sorted_keys))
            ax1.bar(x, counts, color=ACCENT, alpha=0.7, label="# Reviews", width=0.5)
            ax1.set_ylabel("Number of Reviews", color="#64748b", fontsize=8)
            ax1.tick_params(axis="y", colors="#64748b")

            ax2 = ax1.twinx()
            ax2.plot(x, avg_per_month, color=ACCENT_GOLD, marker="o",
                     linewidth=2.5, markersize=7, label="Avg Rating")
            ax2.set_ylim(0, 5.5)
            ax2.set_ylabel("Avg Rating", color=ACCENT_GOLD, fontsize=8)
            ax2.tick_params(axis="y", colors=ACCENT_GOLD)

            ax1.set_xticks(x)
            ax1.set_xticklabels(sorted_keys, rotation=30, ha="right",
                                 color="#334155", fontsize=8)
            ax1.tick_params(axis="x", colors="#334155")

            for spine in ax1.spines.values(): spine.set_edgecolor("#e2e8f0")
            for spine in ax2.spines.values(): spine.set_edgecolor("#e2e8f0")
            ax1.xaxis.grid(False); ax1.yaxis.grid(True, color="#e2e8f0", linewidth=0.6)

            fig.suptitle("Monthly Review Trend", color="#1e293b", fontsize=11, y=1.01)

            h1, l1 = ax1.get_legend_handles_labels()
            h2, l2 = ax2.get_legend_handles_labels()
            ax1.legend(h1+h2, l1+l2, facecolor="#ffffff",
                       labelcolor="#334155", fontsize=8, loc="upper left")

            fig.tight_layout()
            self._embed_fig(fig, self.trend_frame)


# ─────────────────────────────────────────────────────────
#   ADMINS PAGE
# ─────────────────────────────────────────────────────────

class AdminsPage(BasePage):
    def __init__(self, parent, app):
        super().__init__(parent, app)
        self._build()

    def _build(self):
        page_title(self, "🔧 Manage Admins  (MySQL)")
        tk.Label(self, text="All registered admin accounts for ReviewLense.",
                 font=("Segoe UI", 9), bg=BG_DARK, fg=TEXT_GRAY).pack(anchor=tk.W, padx=20)

        cols   = ("ID", "Full Name", "Username", "Email", "Role", "Last Login", "Created")
        widths = (50, 160, 120, 200, 100, 160, 140)
        self.tree = make_table(self, cols, widths)

        info = tk.Label(self, text="💡 To add a new admin, use the 'Create Account' link on the Login screen.",
                        font=("Segoe UI", 9), bg=BG_DARK, fg=TEXT_GRAY)
        info.pack(pady=6)

    def refresh(self):
        for r in self.tree.get_children(): self.tree.delete(r)
        conn = connect_mysql()
        if not conn: return
        cur = conn.cursor()
        cur.execute("SELECT admin_id,fullname,username,email,role,last_login,created_at FROM admins")
        for row in cur.fetchall():
            self.tree.insert("", tk.END, values=row)
        conn.close()


# ─────────────────────────────────────────────────────────
#   LAUNCH FLOW
# ─────────────────────────────────────────────────────────

def _launch_login():
    login = LoginWindow()
    login.mainloop()

    if login.logged_admin:
        app = ReviewLenseApp(login.logged_admin)
        app.mainloop()

if __name__ == "__main__":
    _launch_login()
