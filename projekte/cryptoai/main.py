"""
Crypto Trading Simulator with AI Auto-Pilot Agent

Ky është një projekt plotësisht edukativ me një ndërfaqe grafike (GUI) që përfshin:
- Çmimet e tregut në kohë reale (API ose Simulation)
- Simulator për blerje dhe shitje (Manual dhe AI Auto-Pilot)
- Ndjekës i portofolit dhe fitimeve (Portfolio tracker & PnL tracker)
- Watchlist dhe Histori e plotë e transaksioneve (User vs Bot)
- AI Market Assistant me sinjale të avancuara teknike (SMA, RSI, Trend)
- Vizualizim i çmimeve në grafik me pikat e hyrjes/daljes (Buy/Sell markers)
- Ruajtje dhe ngarkim automatik me JSON

Ky nuk është këshillë financiare. Është simulator për të mësuar Python,
logjikë programimi, GUI dhe menaxhim të të dhënave.
"""

import json
import random
import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import messagebox, ttk
from urllib.error import URLError
from urllib.request import urlopen

APP_DIR = Path(__file__).resolve().parent
SAVE_FILE = APP_DIR / "portfolio.json"

COINS = {
    "bitcoin": {"symbol": "BTC", "base": 68000, "color": "#f59e0b"},
    "ethereum": {"symbol": "ETH", "base": 3600, "color": "#6366f1"},
    "solana": {"symbol": "SOL", "base": 170, "color": "#10b981"},
    "cardano": {"symbol": "ADA", "base": 0.65, "color": "#3b82f6"},
}

COINGECKO_IDS = ",".join(COINS)
COINGECKO_URL = (
    "https://api.coingecko.com/api/v3/simple/price"
    f"?ids={COINGECKO_IDS}&vs_currencies=usd"
)


def default_state():
    return {
        "cash": 10000.0,
        "initial_balance": 10000.0,
        "holdings": {coin: 0.0 for coin in COINS},
        "cost_basis": {coin: 0.0 for coin in COINS},
        "watchlist": ["bitcoin", "ethereum"],
        "trades": [],
        "price_history": {coin: [] for coin in COINS},
        "tick_count": 0,
        "bot_performance": {
            "total_trades": 0,
            "wins": 0,
            "losses": 0,
            "bot_pnl": 0.0
        }
    }


def load_state():
    if not SAVE_FILE.exists():
        return default_state()

    try:
        with SAVE_FILE.open("r", encoding="utf-8") as file:
            state = json.load(file)
    except (json.JSONDecodeError, OSError):
        return default_state()

    fresh = default_state()
    
    # Safely load values
    if "cash" in state:
        fresh["cash"] = float(state["cash"])
    if "initial_balance" in state:
        fresh["initial_balance"] = float(state["initial_balance"])
    if "tick_count" in state:
        fresh["tick_count"] = int(state["tick_count"])
        
    if "holdings" in state:
        for coin in COINS:
            fresh["holdings"][coin] = float(state["holdings"].get(coin, 0.0))
            
    if "cost_basis" in state:
        for coin in COINS:
            fresh["cost_basis"][coin] = float(state["cost_basis"].get(coin, 0.0))
            
    if "price_history" in state:
        for coin in COINS:
            fresh["price_history"][coin] = list(state["price_history"].get(coin, []))[-50:]
            
    if "watchlist" in state:
        fresh["watchlist"] = [coin for coin in state["watchlist"] if coin in COINS]
        
    if "trades" in state:
        fresh["trades"] = list(state["trades"])[-100:]
        
    if "bot_performance" in state:
        fresh["bot_performance"].update(state["bot_performance"])
        
    return fresh


def save_state(state):
    with SAVE_FILE.open("w", encoding="utf-8") as file:
        json.dump(state, file, indent=2)


def demo_prices(current_prices=None):
    prices = {}
    for coin, meta in COINS.items():
        base = current_prices[coin] if current_prices and coin in current_prices else meta["base"]
        # Allow volatility fluctuations around the current price
        movement = random.uniform(0.96, 1.04)
        prices[coin] = round(base * movement, 4)
    return prices


def get_prices(use_api=True, current_prices=None):
    if not use_api:
        return demo_prices(current_prices), "Demo Mode"

    try:
        with urlopen(COINGECKO_URL, timeout=8) as response:
            data = json.loads(response.read().decode("utf-8"))
        prices = {coin: float(data[coin]["usd"]) for coin in COINS}
        return prices, "CoinGecko API"
    except (KeyError, TypeError, ValueError, TimeoutError, URLError, OSError):
        return demo_prices(current_prices), "Demo Mode (API Fail)"


def portfolio_value(state, prices):
    total = state["cash"]
    for coin, amount in state["holdings"].items():
        total += amount * prices[coin]
    return total


def format_money(value):
    return f"${value:,.2f}"


def lighten_color(hex_color, amount=0.25):
    hex_color = hex_color.lstrip('#')
    lv = len(hex_color)
    rgb = tuple(int(hex_color[i:i + lv // 3], 16) for i in range(0, lv, lv // 3))
    new_rgb = [min(255, int(c + (255 - c) * amount)) for c in rgb]
    return '#{:02x}{:02x}{:02x}'.format(*new_rgb)


def calculate_sma(prices, period):
    if len(prices) < period:
        return sum(prices) / len(prices) if prices else 0
    return sum(prices[-period:]) / period


def calculate_rsi(prices, period=14):
    if len(prices) < period + 1:
        return 50.0
    gains = []
    losses = []
    for i in range(len(prices) - period, len(prices)):
        diff = prices[i] - prices[i-1]
        if diff > 0:
            gains.append(diff)
            losses.append(0.0)
        else:
            gains.append(0.0)
            losses.append(abs(diff))
    avg_gain = sum(gains) / period
    avg_loss = sum(losses) / period
    if avg_loss == 0:
        return 100.0
    rs = avg_gain / avg_loss
    return 100.0 - (100.0 / (1.0 + rs))


def get_indicators(history):
    if not history:
        return {
            "sma5": 0, "sma15": 0,
            "sma5_prev": 0, "sma15_prev": 0,
            "rsi": 50, "rsi_prev": 50
        }
    
    sma5 = calculate_sma(history, 5)
    sma15 = calculate_sma(history, 15)
    
    history_prev = history[:-1] if len(history) > 1 else history
    sma5_prev = calculate_sma(history_prev, 5)
    sma15_prev = calculate_sma(history_prev, 15)
    
    rsi = calculate_rsi(history, 14)
    rsi_prev = calculate_rsi(history_prev, 14)
    
    return {
        "sma5": sma5, "sma15": sma15,
        "sma5_prev": sma5_prev, "sma15_prev": sma15_prev,
        "rsi": rsi, "rsi_prev": rsi_prev
    }


def ai_market_signal(coin, prices, history_dict):
    history = history_dict.get(coin, [])
    price = prices[coin]
    
    inds = get_indicators(history)
    sma5 = inds["sma5"]
    sma15 = inds["sma15"]
    sma5_prev = inds["sma5_prev"]
    sma15_prev = inds["sma15_prev"]
    rsi = inds["rsi"]
    
    golden_cross = (sma5 > sma15) and (sma5_prev <= sma15_prev) and (sma15 > 0)
    death_cross = (sma5 < sma15) and (sma5_prev >= sma15_prev) and (sma15 > 0)
    
    if sma5 > sma15:
        trend = "bullish"
    elif sma5 < sma15:
        trend = "bearish"
    else:
        trend = "neutral"
        
    action = "HOLD"
    reason = "Levizje normale pa sinjale te forta."
    risk = "low"
    
    if rsi < 30:
        action = "BUY"
        risk = "medium"
        reason = f"RSI është {rsi:.1f} (Oversold). Çmimi është shumë i zbritur dhe pritet një korrigjim lart."
    elif rsi > 70:
        action = "SELL"
        risk = "medium"
        reason = f"RSI është {rsi:.1f} (Overbought). Çmimi ka shkuar shumë lart dhe mund të fillojë rënia."
    elif golden_cross:
        action = "BUY"
        risk = "medium"
        reason = f"Golden Cross! SMA-5 kaloi mbi SMA-15 ({format_money(sma15)}). Sinjalizon fillimin e trendit rritës."
    elif death_cross:
        action = "SELL"
        risk = "high"
        reason = f"Death Cross! SMA-5 kaloi nën SMA-15 ({format_money(sma15)}). Sinjalizon fillimin e trendit rënës."
    else:
        if trend == "bullish":
            action = "HOLD"
            risk = "low"
            reason = "Trendi afatshkurtër është pozitiv (SMA-5 > SMA-15). RSI është stabël. Mbaj pozicionin."
        elif trend == "bearish":
            action = "HOLD"
            risk = "low"
            reason = "Trendi afatshkurtër është negativ (SMA-5 < SMA-15). Mos blej për momentin."
            
    previous = history[-2] if len(history) >= 2 else price
    change_percent = ((price - previous) / previous) * 100 if previous else 0
    
    return {
        "coin": coin,
        "trend": trend,
        "action": action,
        "risk": risk,
        "change_percent": change_percent,
        "reason": reason,
        "rsi": rsi,
        "sma5": sma5,
        "sma15": sma15
    }


class CryptoTradingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Crypto Trading Simulator with AI Agent")
        self.root.geometry("1180x750")
        self.root.minsize(1080, 700)

        self.state = load_state()
        self.prices, self.price_source = get_prices(use_api=False)
        
        # UI Bindings
        self.selected_coin = tk.StringVar(value="bitcoin")
        self.trade_amount = tk.StringVar(value="100")
        self.use_api = tk.BooleanVar(value=False)
        self.status = tk.StringVar(value="Simulatori është gati.")
        
        # AI Bot Control State
        self.bot_active = tk.BooleanVar(value=False)
        self.bot_trade_fraction = tk.IntVar(value=10) # 10% of cash or holdings
        self.bot_speed = tk.IntVar(value=3) # seconds per cycle
        self.bot_loop_id = None

        self.setup_styles()
        self.build_layout()
        self.refresh_market()

    def setup_styles(self):
        self.root.configure(bg="#f1f5f9")
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("App.TFrame", background="#f1f5f9")
        style.configure("Card.TFrame", background="#ffffff", relief="flat", borderwidth=1)
        style.configure("Title.TLabel", background="#f1f5f9", foreground="#0f172a", font=("Segoe UI", 22, "bold"))
        style.configure("Sub.TLabel", background="#f1f5f9", foreground="#64748b", font=("Segoe UI", 10))
        style.configure("CardTitle.TLabel", background="#ffffff", foreground="#0f172a", font=("Segoe UI", 12, "bold"))
        style.configure("Body.TLabel", background="#ffffff", foreground="#334155", font=("Segoe UI", 10))
        style.configure("Value.TLabel", background="#ffffff", foreground="#0f172a", font=("Segoe UI", 15, "bold"))
        style.configure("Treeview", rowheight=26, font=("Segoe UI", 9), background="#ffffff", fieldbackground="#ffffff")
        style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"), background="#e2e8f0", foreground="#0f172a")

    def make_btn(self, parent, text, bg, fg, command, font=("Segoe UI", 9, "bold"), **kwargs):
        btn = tk.Button(
            parent, text=text, bg=bg, fg=fg, command=command, font=font,
            relief="flat", activebackground=lighten_color(bg, 0.1), activeforeground=fg,
            padx=10, pady=5, cursor="hand2", **kwargs
        )
        btn.bind("<Enter>", lambda e: btn.config(bg=lighten_color(bg, 0.15)))
        btn.bind("<Leave>", lambda e: btn.config(bg=bg))
        return btn

    def build_layout(self):
        # Outer container
        outer = ttk.Frame(self.root, padding=16, style="App.TFrame")
        outer.pack(fill="both", expand=True)
        outer.columnconfigure(0, weight=3) # Market & Chart & History
        outer.columnconfigure(1, weight=2) # Portfolio & AI Auto-Pilot Controls
        outer.rowconfigure(1, weight=1)

        # Header panel
        header = ttk.Frame(outer, style="App.TFrame")
        header.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 12))
        header.columnconfigure(0, weight=1)

        ttk.Label(header, text="Crypto Trading Simulator & AI Bot", style="Title.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(
            header,
            text="Tregto me dorë ose aktivizo AI Auto-Pilot për të analizuar tregun dhe kryer blerje/shitje automatike.",
            style="Sub.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(2, 0))

        actions = ttk.Frame(header, style="App.TFrame")
        actions.grid(row=0, column=1, rowspan=2, sticky="e")
        ttk.Checkbutton(actions, text="Përdor API", variable=self.use_api, command=self.refresh_market).pack(side="left", padx=(0, 10))
        self.make_btn(actions, "Përditëso", "#6366f1", "#ffffff", self.refresh_market).pack(side="left", padx=3)
        self.make_btn(actions, "Ruaj", "#10b981", "#ffffff", self.save).pack(side="left", padx=3)
        self.make_btn(actions, "Reset", "#ef4444", "#ffffff", self.reset).pack(side="left", padx=3)

        # Left Column (Market + Chart + Trade History)
        left = ttk.Frame(outer, style="App.TFrame")
        left.grid(row=1, column=0, sticky="nsew", padx=(0, 8))
        left.rowconfigure(1, weight=2) # Chart takes more vertical space
        left.rowconfigure(2, weight=1) # History
        left.columnconfigure(0, weight=1)

        # Right Column (Portfolio + Manual Trade + AI Bot Control)
        right = ttk.Frame(outer, style="App.TFrame")
        right.grid(row=1, column=1, sticky="nsew", padx=(8, 0))
        right.rowconfigure(2, weight=1) # AI assistant panel takes space
        right.columnconfigure(0, weight=1)

        # Build Panels
        self.build_market_panel(left)
        self.build_chart_panel(left)
        self.build_history_panel(left)
        
        self.build_portfolio_panel(right)
        self.build_bot_control_panel(right)
        self.build_ai_panel(right)
        self.build_watchlist_panel(right)

        # Status Bar
        status_bar = ttk.Frame(outer, style="App.TFrame")
        status_bar.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(10, 0))
        status_bar.columnconfigure(0, weight=1)
        ttk.Label(status_bar, textvariable=self.status, style="Sub.TLabel").grid(row=0, column=0, sticky="w")

    def build_market_panel(self, parent):
        card = ttk.Frame(parent, padding=12, style="Card.TFrame")
        card.grid(row=0, column=0, sticky="ew", pady=(0, 8))
        card.columnconfigure(0, weight=1)

        header = ttk.Frame(card, style="Panel.TFrame")
        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text="Çmimet e Tregut", style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
        self.source_label = ttk.Label(header, text="", style="Body.TLabel")
        self.source_label.grid(row=0, column=1, sticky="e")

        # Treeview table
        self.market_tree = ttk.Treeview(card, columns=("symbol", "price", "change", "signal"), show="headings", height=4)
        self.market_tree.heading("symbol", text="Monedha")
        self.market_tree.heading("price", text="Çmimi")
        self.market_tree.heading("change", text="Lëvizja e Fundit")
        self.market_tree.heading("signal", text="Rekomandimi AI")
        
        self.market_tree.column("symbol", width=120)
        self.market_tree.column("price", width=110, anchor="e")
        self.market_tree.column("change", width=110, anchor="e")
        self.market_tree.column("signal", width=120, anchor="center")
        
        self.market_tree.grid(row=1, column=0, sticky="ew", pady=(8, 0))
        self.market_tree.bind("<<TreeviewSelect>>", self.select_coin_from_market)

    def build_chart_panel(self, parent):
        card = ttk.Frame(parent, padding=12, style="Card.TFrame")
        card.grid(row=1, column=0, sticky="nsew", pady=4)
        card.columnconfigure(0, weight=1)
        card.rowconfigure(1, weight=1)

        ttk.Label(card, text="Grafiku i Çmimit (B=Buy, S=Sell)", style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
        
        self.chart_canvas = tk.Canvas(card, height=190, bg="#0f172a", highlightthickness=0)
        self.chart_canvas.grid(row=1, column=0, sticky="nsew", pady=(8, 0))
        self.chart_canvas.bind("<Configure>", lambda event: self.draw_chart())

    def build_history_panel(self, parent):
        card = ttk.Frame(parent, padding=12, style="Card.TFrame")
        card.grid(row=2, column=0, sticky="nsew", pady=(8, 0))
        card.rowconfigure(1, weight=1)
        card.columnconfigure(0, weight=1)

        ttk.Label(card, text="Historia e Transaksioneve", style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")

        self.history_tree = ttk.Treeview(
            card,
            columns=("time", "by", "action", "coin", "amount", "usd", "pnl"),
            show="headings",
            height=6,
        )
        for col, title, width, anchor in (
            ("time", "Koha", 120, "w"),
            ("by", "Kush", 65, "center"),
            ("action", "Veprimi", 70, "center"),
            ("coin", "Kripto", 75, "center"),
            ("amount", "Sasia", 100, "e"),
            ("usd", "USD", 95, "e"),
            ("pnl", "Fitimi/Humbja", 95, "e"),
        ):
            self.history_tree.heading(col, text=title)
            self.history_tree.column(col, width=width, anchor=anchor)
        self.history_tree.grid(row=1, column=0, sticky="nsew", pady=(8, 0))

    def build_portfolio_panel(self, parent):
        card = ttk.Frame(parent, padding=12, style="Card.TFrame")
        card.grid(row=0, column=0, sticky="ew", pady=(0, 6))
        card.columnconfigure(0, weight=1)

        ttk.Label(card, text="Portofoli & Performanca", style="CardTitle.TLabel").grid(row=0, column=0, columnspan=2, sticky="w")

        # Stats summary row 1
        summary1 = ttk.Frame(card, style="Panel.TFrame")
        summary1.grid(row=1, column=0, sticky="ew", pady=(6, 4))
        summary1.columnconfigure(0, weight=1)
        summary1.columnconfigure(1, weight=1)

        ttk.Label(summary1, text="Cash i Lirë", style="Body.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(summary1, text="Vlera Totale e Portofolit", style="Body.TLabel").grid(row=0, column=1, sticky="w")
        self.cash_label = ttk.Label(summary1, text="$0.00", style="Value.TLabel")
        self.cash_label.grid(row=1, column=0, sticky="w")
        self.total_label = ttk.Label(summary1, text="$0.00", style="Value.TLabel")
        self.total_label.grid(row=1, column=1, sticky="w")

        # Stats summary row 2 (PnL Performance Metrics)
        summary2 = ttk.Frame(card, style="Panel.TFrame")
        summary2.grid(row=2, column=0, sticky="ew", pady=(4, 8))
        summary2.columnconfigure(0, weight=1)
        summary2.columnconfigure(1, weight=1)

        ttk.Label(summary2, text="P&L Total (Fitimi)", style="Body.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(summary2, text="ROI %", style="Body.TLabel").grid(row=0, column=1, sticky="w")
        self.pnl_label = ttk.Label(summary2, text="$0.00", font=("Segoe UI", 12, "bold"), background="#ffffff")
        self.pnl_label.grid(row=1, column=0, sticky="w")
        self.roi_label = ttk.Label(summary2, text="0.00%", font=("Segoe UI", 12, "bold"), background="#ffffff")
        self.roi_label.grid(row=1, column=1, sticky="w")

        self.portfolio_tree = ttk.Treeview(
            card,
            columns=("coin", "amount", "cost_basis", "value"),
            show="headings",
            height=4,
        )
        self.portfolio_tree.heading("coin", text="Monedha")
        self.portfolio_tree.heading("amount", text="Sasia")
        self.portfolio_tree.heading("cost_basis", text="Çmimi Mesatar")
        self.portfolio_tree.heading("value", text="Vlera Aktuale")
        
        self.portfolio_tree.column("coin", width=80)
        self.portfolio_tree.column("amount", width=105, anchor="e")
        self.portfolio_tree.column("cost_basis", width=110, anchor="e")
        self.portfolio_tree.column("value", width=110, anchor="e")
        self.portfolio_tree.grid(row=3, column=0, sticky="ew")

    def build_bot_control_panel(self, parent):
        card = ttk.Frame(parent, padding=12, style="Card.TFrame")
        card.grid(row=1, column=0, sticky="ew", pady=6)
        card.columnconfigure(0, weight=1)

        ttk.Label(card, text="AI Auto-Pilot & Tregtimi Manual", style="CardTitle.TLabel").grid(row=0, column=0, columnspan=2, sticky="w")

        # Bot active toggle frame
        bot_frame = ttk.Frame(card, style="Panel.TFrame")
        bot_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(8, 4))
        bot_frame.columnconfigure(1, weight=1)

        ttk.Label(bot_frame, text="AI Auto-Pilot:", style="Body.TLabel").grid(row=0, column=0, sticky="w")
        self.bot_status_btn = self.make_btn(
            bot_frame, "AKTIVIZO ROBOTIN (OFF)", "#ef4444", "#ffffff", self.toggle_bot, width=24
        )
        self.bot_status_btn.grid(row=0, column=1, sticky="e")

        # Bot sliders (Trade size fraction and loop interval speed)
        sliders = ttk.Frame(card, style="Panel.TFrame")
        sliders.grid(row=2, column=0, columnspan=2, sticky="ew", pady=4)
        sliders.columnconfigure(1, weight=1)

        ttk.Label(sliders, text="Madhësia e Urdhërit (%):", style="Body.TLabel").grid(row=0, column=0, sticky="w")
        self.fraction_label = ttk.Label(sliders, text="10%", style="Body.TLabel")
        self.fraction_label.grid(row=0, column=2, sticky="e")
        
        self.fraction_scale = ttk.Scale(
            sliders, from_=5, to=100, variable=self.bot_trade_fraction, orient="horizontal",
            command=lambda v: self.fraction_label.config(text=f"{int(float(v))}%")
        )
        self.fraction_scale.grid(row=0, column=1, sticky="ew", padx=8)

        ttk.Label(sliders, text="Shpejtësia e Bot-it (sekonda):", style="Body.TLabel").grid(row=1, column=0, sticky="w")
        self.speed_label = ttk.Label(sliders, text="3s", style="Body.TLabel")
        self.speed_label.grid(row=1, column=2, sticky="e")
        
        self.speed_scale = ttk.Scale(
            sliders, from_=1, to=15, variable=self.bot_speed, orient="horizontal",
            command=lambda v: self.speed_label.config(text=f"{int(float(v))}s")
        )
        self.speed_scale.grid(row=1, column=1, sticky="ew", padx=8, pady=4)

        # AI Bot performance stats sub-panel
        bot_stats = ttk.Frame(card, style="Panel.TFrame")
        bot_stats.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(4, 8))
        bot_stats.columnconfigure(0, weight=1)
        bot_stats.columnconfigure(1, weight=1)
        bot_stats.columnconfigure(2, weight=1)

        ttk.Label(bot_stats, text="Urdhëra Bot", style="Body.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Label(bot_stats, text="P&L Bot", style="Body.TLabel").grid(row=0, column=1, sticky="w")
        ttk.Label(bot_stats, text="Win Rate Bot", style="Body.TLabel").grid(row=0, column=2, sticky="w")

        self.bot_orders_lbl = ttk.Label(bot_stats, text="0", style="Value.TLabel")
        self.bot_orders_lbl.grid(row=1, column=0, sticky="w")
        
        self.bot_pnl_lbl = ttk.Label(bot_stats, text="$0.00", style="Value.TLabel")
        self.bot_pnl_lbl.grid(row=1, column=1, sticky="w")
        
        self.bot_win_lbl = ttk.Label(bot_stats, text="0%", style="Value.TLabel")
        self.bot_win_lbl.grid(row=1, column=2, sticky="w")

        # Separator line
        ttk.Separator(card, orient="horizontal").grid(row=4, column=0, columnspan=2, sticky="ew", pady=8)

        # Manual trade controls
        trade = ttk.Frame(card, style="Panel.TFrame")
        trade.grid(row=5, column=0, columnspan=2, sticky="ew")
        trade.columnconfigure(1, weight=1)

        ttk.Label(trade, text="Kripto", style="Body.TLabel").grid(row=0, column=0, sticky="w")
        ttk.Combobox(trade, textvariable=self.selected_coin, values=list(COINS), state="readonly").grid(
            row=0, column=1, sticky="ew", pady=2, padx=(8, 0)
        )
        ttk.Label(trade, text="Sasia (USD / Coin)", style="Body.TLabel").grid(row=1, column=0, sticky="w")
        ttk.Entry(trade, textvariable=self.trade_amount).grid(row=1, column=1, sticky="ew", pady=2, padx=(8, 0))

        buttons = ttk.Frame(trade, style="Panel.TFrame")
        buttons.grid(row=2, column=0, columnspan=2, sticky="ew", pady=(6, 0))
        buttons.columnconfigure(0, weight=1)
        buttons.columnconfigure(1, weight=1)
        
        self.make_btn(buttons, "Blej me USD", "#10b981", "#ffffff", self.manual_buy).grid(row=0, column=0, sticky="ew", padx=(0, 4))
        self.make_btn(buttons, "Shit me Sasi", "#ef4444", "#ffffff", self.manual_sell).grid(row=0, column=1, sticky="ew", padx=(4, 0))

    def build_ai_panel(self, parent):
        card = ttk.Frame(parent, padding=12, style="Card.TFrame")
        card.grid(row=2, column=0, sticky="nsew", pady=6)
        card.rowconfigure(1, weight=1)
        card.columnconfigure(0, weight=1)

        ttk.Label(card, text="AI Market Assistant (Sinjalet & Analiza)", style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
        
        self.ai_text = tk.Text(
            card,
            height=6,
            wrap="word",
            bg="#f8fafc",
            fg="#0f172a",
            relief="flat",
            padx=10,
            pady=10,
            font=("Segoe UI", 9),
        )
        self.ai_text.grid(row=1, column=0, sticky="nsew", pady=(8, 0))
        self.ai_text.configure(state="disabled")

    def build_watchlist_panel(self, parent):
        card = ttk.Frame(parent, padding=12, style="Card.TFrame")
        card.grid(row=3, column=0, sticky="ew", pady=(6, 0))
        card.columnconfigure(0, weight=1)

        header = ttk.Frame(card, style="Panel.TFrame")
        header.grid(row=0, column=0, columnspan=2, sticky="ew")
        header.columnconfigure(0, weight=1)
        ttk.Label(header, text="Watchlist", style="CardTitle.TLabel").grid(row=0, column=0, sticky="w")
        
        btn_frame = ttk.Frame(header, style="Panel.TFrame")
        btn_frame.grid(row=0, column=1, sticky="e")
        self.make_btn(btn_frame, "Shto", "#475569", "#ffffff", self.add_watchlist).pack(side="left", padx=2)
        self.make_btn(btn_frame, "Hiq", "#64748b", "#ffffff", self.remove_watchlist).pack(side="left", padx=2)
        
        self.watchlist_text = ttk.Label(card, text="", style="Body.TLabel", wraplength=420)
        self.watchlist_text.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(8, 0))

    def toggle_bot(self):
        if self.bot_active.get():
            # Stop the bot
            self.bot_active.set(False)
            self.bot_status_btn.config(text="AKTIVIZO ROBOTIN (OFF)", bg="#ef4444")
            if self.bot_loop_id:
                self.root.after_cancel(self.bot_loop_id)
                self.bot_loop_id = None
            self.status.set("AI Auto-Pilot u çaktivizua.")
        else:
            # Start the bot
            self.bot_active.set(True)
            self.bot_status_btn.config(text="ROBOTI AKTIV (ON)", bg="#10b981")
            self.status.set("AI Auto-Pilot u aktivizua.")
            self.run_bot_loop()

    def run_bot_loop(self):
        if not self.bot_active.get():
            return
            
        # Refresh and auto trade
        self.refresh_market()
        self.execute_auto_trades()
        
        # Schedule next iteration
        delay_ms = max(500, int(self.bot_speed.get() * 1000))
        self.bot_loop_id = self.root.after(delay_ms, self.run_bot_loop)

    def execute_auto_trades(self):
        if not self.bot_active.get():
            return
            
        for coin in COINS:
            signal = ai_market_signal(coin, self.prices, self.state["price_history"])
            action = signal["action"]
            
            # Read last trade for this coin to avoid spamming the same order type
            last_trade = None
            for t in reversed(self.state["trades"]):
                if t["coin"] == coin:
                    last_trade = t
                    break
            last_action = last_trade["action"] if last_trade else None
            
            fraction = self.bot_trade_fraction.get() / 100.0
            
            if action == "BUY" and last_action != "buy":
                # Buy using fraction of cash
                dollars = self.state["cash"] * fraction
                if dollars >= 10.0:  # Minimum order $10
                    self.execute_buy(coin, dollars, by="bot")
            elif action == "SELL" and last_action != "sell":
                # Sell fraction of coin holdings
                holdings = self.state["holdings"][coin]
                if holdings > 0.000001:
                    amount_to_sell = holdings * fraction
                    self.execute_sell(coin, amount_to_sell, by="bot")

    def refresh_market(self):
        self.state["tick_count"] += 1
        
        # Pull prices
        self.prices, self.price_source = get_prices(self.use_api.get(), self.prices)
        
        # Append to price history
        for coin, price in self.prices.items():
            self.state["price_history"].setdefault(coin, []).append(price)
            # Keep history to max 50 points
            self.state["price_history"][coin] = self.state["price_history"][coin][-50:]

        self.status.set(f"Tregu u përditësua nga {self.price_source} në {datetime.now().strftime('%H:%M:%S')}.")
        self.update_all_views()

    def update_all_views(self):
        self.update_market()
        self.update_portfolio()
        self.update_history()
        self.update_watchlist()
        self.update_ai()
        self.draw_chart()

    def update_market(self):
        self.source_label.configure(text=f"Burimi: {self.price_source}")
        self.market_tree.delete(*self.market_tree.get_children())

        for coin, meta in COINS.items():
            history = self.state["price_history"].get(coin, [])
            last_move = 0.0
            if len(history) >= 2 and history[-2]:
                last_move = ((history[-1] - history[-2]) / history[-2]) * 100
                
            # Get current signal
            signal = ai_market_signal(coin, self.prices, self.state["price_history"])
            sig_text = signal["action"]
            if sig_text == "BUY":
                sig_display = "🟢 BLEJ"
            elif sig_text == "SELL":
                sig_display = "🔴 SHIT"
            else:
                sig_display = "⚪ MBAJ"
                
            self.market_tree.insert(
                "",
                tk.END,
                iid=coin,
                values=(
                    f"{meta['symbol']} - {coin.title()}",
                    format_money(self.prices[coin]),
                    f"{last_move:+.2f}%",
                    sig_display
                ),
            )

        self.market_tree.selection_set(self.selected_coin.get())

    def update_portfolio(self):
        # Update overall stats labels
        net_worth = portfolio_value(self.state, self.prices)
        initial = self.state.get("initial_balance", 10000.0)
        pnl = net_worth - initial
        roi = (pnl / initial) * 100 if initial else 0.0
        
        self.cash_label.configure(text=format_money(self.state["cash"]))
        self.total_label.configure(text=format_money(net_worth))
        
        pnl_color = "#10b981" if pnl >= 0 else "#ef4444"
        self.pnl_label.configure(text=f"{pnl:+.2f}$", foreground=pnl_color)
        self.roi_label.configure(text=f"{roi:+.2f}%", foreground=pnl_color)

        # Update bot stats
        perf = self.state.get("bot_performance", {"total_trades": 0, "wins": 0, "losses": 0, "bot_pnl": 0.0})
        self.bot_orders_lbl.configure(text=str(perf["total_trades"]))
        self.bot_pnl_lbl.configure(
            text=f"{perf['bot_pnl']:+.2f}$", 
            foreground="#10b981" if perf["bot_pnl"] >= 0 else "#ef4444"
        )
        total_wins_losses = perf["wins"] + perf["losses"]
        win_rate = (perf["wins"] / total_wins_losses * 100) if total_wins_losses > 0 else 0.0
        self.bot_win_lbl.configure(text=f"{win_rate:.0f}%")

        # Update holdings tree
        self.portfolio_tree.delete(*self.portfolio_tree.get_children())
        for coin, amount in self.state["holdings"].items():
            basis = self.state["cost_basis"].get(coin, 0.0)
            value = amount * self.prices[coin]
            self.portfolio_tree.insert(
                "",
                tk.END,
                values=(
                    COINS[coin]["symbol"],
                    f"{amount:.6f}",
                    format_money(basis),
                    format_money(value),
                ),
            )

    def update_history(self):
        self.history_tree.delete(*self.history_tree.get_children())
        # Show last 30 trades
        for trade in reversed(self.state["trades"][-30:]):
            pnl_val = trade.get("pnl", 0.0)
            by_tag = "🤖 Bot" if trade.get("by", "user") == "bot" else "👤 Ti"
            action_tag = "🔵 BLEJ" if trade["action"] == "buy" else "🟠 SHIT"
            
            pnl_text = format_money(pnl_val) if (trade["action"] == "sell" and pnl_val != 0.0) else "-"
            
            self.history_tree.insert(
                "",
                tk.END,
                values=(
                    trade["time"],
                    by_tag,
                    action_tag,
                    COINS[trade["coin"]]["symbol"],
                    f"{trade['amount']:.6f}",
                    format_money(trade["usd"]),
                    pnl_text
                ),
            )

    def update_watchlist(self):
        if not self.state["watchlist"]:
            self.watchlist_text.configure(text="Watchlist është bosh.")
            return

        items = []
        for coin in self.state["watchlist"]:
            items.append(f"{COINS[coin]['symbol']} {format_money(self.prices[coin])}")
        self.watchlist_text.configure(text="  |  ".join(items))

    def update_ai(self):
        lines = []
        # Show signals for coins in watchlist, or at least first 2 coins
        target_coins = self.state["watchlist"] if self.state["watchlist"] else list(COINS)[:2]
        
        for coin in target_coins:
            signal = ai_market_signal(coin, self.prices, self.state["price_history"])
            trend_symbol = "📈 BULLISH" if signal["trend"] == "bullish" else "📉 BEARISH" if signal["trend"] == "bearish" else "📊 NEUTRAL"
            lines.append(
                f"🪙 {COINS[coin]['symbol']} - {coin.upper()}:\n"
                f"  Rekomandimi: {signal['action']} (Rreziku: {signal['risk'].upper()})\n"
                f"  Trendi: {trend_symbol} | RSI: {signal['rsi']:.1f} | SMA-5/15 Cross: {'PO' if signal['rsi'] > 70 or signal['rsi'] < 30 else 'JO'}\n"
                f"  Arsyeja: {signal['reason']}"
            )

        self.ai_text.configure(state="normal")
        self.ai_text.delete("1.0", tk.END)
        self.ai_text.insert(tk.END, "\n\n".join(lines))
        self.ai_text.configure(state="disabled")

    def draw_chart(self):
        canvas = self.chart_canvas
        canvas.delete("all")
        width = max(canvas.winfo_width(), 320)
        height = max(canvas.winfo_height(), 150)
        coin = self.selected_coin.get()
        values = self.state["price_history"].get(coin, [])

        canvas.create_text(16, 16, anchor="w", fill="#f8fafc", font=("Segoe UI", 10, "bold"), text=f"Lëvizja e Çmimit: {coin.title()} ({COINS[coin]['symbol']})")

        if len(values) < 2:
            canvas.create_text(
                width / 2, height / 2, fill="#94a3b8", font=("Segoe UI", 10),
                text="Kliko 'Përditëso' disa herë për të grumbulluar të dhëna dhe vizualizuar grafikun."
            )
            return

        min_price = min(values)
        max_price = max(values)
        price_range = max(max_price - min_price, 0.0001)
        left, right, top, bottom = 45, width - 25, 42, height - 24

        # Draw grid axes and dashlines
        canvas.create_line(left, bottom, right, bottom, fill="#334155")
        canvas.create_line(left, top, left, bottom, fill="#334155")
        for i in range(1, 4):
            y_grid = top + (i / 4) * (bottom - top)
            canvas.create_line(left, y_grid, right, y_grid, fill="#1e293b", dash=(2, 2))

        # Chart plot line
        points = []
        for index, value in enumerate(values):
            x = left + (index / (len(values) - 1)) * (right - left)
            y = bottom - ((value - min_price) / price_range) * (bottom - top)
            points.extend([x, y])

        canvas.create_line(points, fill=COINS[coin]["color"], width=3, smooth=True)
        
        # Max/min price labels
        canvas.create_text(left - 8, top, anchor="e", fill="#94a3b8", text=format_money(max_price), font=("Segoe UI", 8))
        canvas.create_text(left - 8, bottom, anchor="e", fill="#94a3b8", text=format_money(min_price), font=("Segoe UI", 8))

        # Draw buy/sell indicator markers
        start_tick = self.state["tick_count"] - len(values) + 1
        
        for trade in self.state["trades"]:
            if trade["coin"] != coin:
                continue
            trade_tick = trade.get("tick")
            if trade_tick is None or trade_tick < start_tick:
                continue
                
            index = trade_tick - start_tick
            if 0 <= index < len(values):
                x = left + (index / (len(values) - 1)) * (right - left)
                y = bottom - ((trade["price"] - min_price) / price_range) * (bottom - top)
                
                action = trade["action"]
                by = trade.get("by", "user")
                
                # Markers: Green up-arrow for buy, Red down-arrow for sell
                color = "#10b981" if action == "buy" else "#ef4444"
                char_lbl = "B" if action == "buy" else "S"
                
                if action == "buy":
                    canvas.create_polygon(x, y - 8, x - 5, y + 2, x + 5, y + 2, fill=color, outline="#ffffff", width=1)
                    canvas.create_text(x, y + 10, text=char_lbl, fill="#ffffff", font=("Segoe UI", 7, "bold"))
                else:
                    canvas.create_polygon(x, y + 8, x - 5, y - 2, x + 5, y - 2, fill=color, outline="#ffffff", width=1)
                    canvas.create_text(x, y - 10, text=char_lbl, fill="#ffffff", font=("Segoe UI", 7, "bold"))

    def select_coin_from_market(self, _event):
        selection = self.market_tree.selection()
        if selection:
            self.selected_coin.set(selection[0])
            self.draw_chart()

    def get_trade_number(self):
        try:
            value = float(self.trade_amount.get())
        except ValueError:
            messagebox.showerror("Gabim", "Ju lutem shkruani një numër të vlefshëm.")
            return None

        if value <= 0:
            messagebox.showerror("Gabim", "Sasia duhet të jetë më e madhe se zero.")
            return None
        return value

    def manual_buy(self):
        dollars = self.get_trade_number()
        if dollars is None:
            return
        self.execute_buy(self.selected_coin.get(), dollars, by="user")

    def manual_sell(self):
        amount = self.get_trade_number()
        if amount is None:
            return
        self.execute_sell(self.selected_coin.get(), amount, by="user")

    def execute_buy(self, coin, dollars, by="user"):
        if dollars > self.state["cash"]:
            if by == "user":
                messagebox.showerror("Cash i pamjaftueshëm", "Nuk keni cash të mjaftueshëm për këtë blerje.")
            return False

        price = self.prices[coin]
        amount = dollars / price
        
        old_amount = self.state["holdings"][coin]
        old_basis = self.state["cost_basis"].get(coin, 0.0)

        # Update holdings and cash balance
        self.state["cash"] -= dollars
        self.state["holdings"][coin] += amount
        
        # Calculate new cost basis
        if self.state["holdings"][coin] > 0:
            self.state["cost_basis"][coin] = (old_amount * old_basis + dollars) / self.state["holdings"][coin]

        # Log trade
        self.add_trade("buy", coin, amount, dollars, price, by)
        
        # Update view
        self.update_all_views()
        return True

    def execute_sell(self, coin, amount, by="user"):
        if amount > self.state["holdings"][coin]:
            if by == "user":
                messagebox.showerror("Sasi e pamjaftueshme", "Nuk keni sasi të mjaftueshme për këtë shitje.")
            return False

        price = self.prices[coin]
        dollars = amount * price
        
        # PnL math
        basis = self.state["cost_basis"].get(coin, 0.0)
        pnl = amount * (price - basis) if basis > 0 else 0.0

        # Update holdings and cash
        self.state["holdings"][coin] -= amount
        self.state["cash"] += dollars

        if self.state["holdings"][coin] <= 0.000001:
            self.state["holdings"][coin] = 0.0
            self.state["cost_basis"][coin] = 0.0

        # Log trade
        self.add_trade("sell", coin, amount, dollars, price, by, pnl)

        # Log performance stats for bot
        if by == "bot":
            self.state["bot_performance"]["total_trades"] += 1
            self.state["bot_performance"]["bot_pnl"] += pnl
            if pnl > 0:
                self.state["bot_performance"]["wins"] += 1
            else:
                self.state["bot_performance"]["losses"] += 1

        # Update view
        self.update_all_views()
        return True

    def add_trade(self, action, coin, amount, dollars, price, by="user", pnl=0.0):
        self.state["trades"].append(
            {
                "time": datetime.now().strftime("%H:%M:%S"),
                "action": action,
                "coin": coin,
                "amount": amount,
                "usd": dollars,
                "price": price,
                "by": by,
                "pnl": pnl,
                "tick": self.state["tick_count"]
            }
        )
        self.state["trades"] = self.state["trades"][-100:]

    def add_watchlist(self):
        coin = self.selected_coin.get()
        if coin not in self.state["watchlist"]:
            self.state["watchlist"].append(coin)
            self.status.set(f"{COINS[coin]['symbol']} u shtua në watchlist.")
        else:
            self.status.set(f"{COINS[coin]['symbol']} është tashmë në watchlist.")
        self.update_all_views()

    def remove_watchlist(self):
        coin = self.selected_coin.get()
        if coin in self.state["watchlist"]:
            self.state["watchlist"].remove(coin)
            self.status.set(f"{COINS[coin]['symbol']} u hoq nga watchlist.")
        else:
            self.status.set(f"{COINS[coin]['symbol']} nuk është në watchlist.")
        self.update_all_views()

    def save(self):
        save_state(self.state)
        self.status.set(f"Portofoli u ruajt me sukses tek '{SAVE_FILE.name}'.")

    def reset(self):
        if not messagebox.askyesno("Resetim", "A dëshironi ta riktheni simulatorin në gjendjen fillestare?"):
            return
        if self.bot_active.get():
            self.toggle_bot()
            
        self.state = default_state()
        self.prices, self.price_source = get_prices(use_api=False)
        self.refresh_market()
        self.status.set("Simulatori u resetua tërësisht.")


def main():
    root = tk.Tk()
    app = CryptoTradingApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
