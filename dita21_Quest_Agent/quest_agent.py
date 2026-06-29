import json
import random
import sys
import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import messagebox, ttk
from tkinter.scrolledtext import ScrolledText


BASE_DIR = Path(__file__).resolve().parents[1]
SAVE_FILE = BASE_DIR / "quest_save.json"
HISTORY_FILE = BASE_DIR / "quest_history.json"


MISSIONS = [
    {
        "id": "python_gate",
        "title": "Porta e Python-it",
        "topic": "Python basics",
        "task": "Shpjego cfare ben nje funksion ne Python.",
        "reward_xp": 35,
        "reward_coins": 10,
        "item": "python_key",
    },
    {
        "id": "json_archive",
        "title": "Arkiva JSON",
        "topic": "JSON files",
        "task": "Trego pse JSON perdoret per ruajtje te dhenash.",
        "reward_xp": 45,
        "reward_coins": 15,
        "item": "archive_badge",
    },
    {
        "id": "agent_lab",
        "title": "Laboratori i Agentit",
        "topic": "AI Agents",
        "task": "Pershkruaj dallimin mes intent-it dhe tool-it.",
        "reward_xp": 60,
        "reward_coins": 20,
        "item": "agent_core",
    },
    {
        "id": "workflow_bridge",
        "title": "Ura e Workflow-it",
        "topic": "Workflow",
        "task": "Ndaje nje qellim ne 3 hapa te qarte.",
        "reward_xp": 70,
        "reward_coins": 25,
        "item": "workflow_map",
    },
]

QUIZ_QUESTIONS = [
    {
        "question": "Cili format perdoret shpesh per te ruajtur te dhena ne file?",
        "answer": "json",
        "hint": "E ke perdorur ne ditet 19 dhe 20.",
    },
    {
        "question": "Cili keyword perdoret per te krijuar funksion ne Python?",
        "answer": "def",
        "hint": "Fillon shumicen e funksioneve ne keto ushtrime.",
    },
    {
        "question": "Si quhet qellimi i kuptuar nga input-i i perdoruesit?",
        "answer": "intent",
        "hint": "Funksioni detect_intent e kthen kete.",
    },
    {
        "question": "Si quhet veprimi konkret qe agjenti perdor per te bere pune?",
        "answer": "tool",
        "hint": "calculator_tool dhe planner_tool jane shembuj.",
    },
]

history = []
state = {}


def create_default_state():
    return {
        "player_name": "",
        "level": 1,
        "xp": 0,
        "energy": 100,
        "coins": 25,
        "inventory": ["notebook"],
        "completed_missions": [],
        "active_mission": None,
    }


def load_json_file(file_path, fallback):
    if not file_path.exists():
        return fallback

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, type(fallback)) else fallback
    except (OSError, json.JSONDecodeError):
        return fallback


def save_json_file(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def load_game():
    global history, state

    saved_state = load_json_file(SAVE_FILE, create_default_state())
    state = create_default_state()
    state.update(saved_state)
    history = load_json_file(HISTORY_FILE, [])


def save_game():
    save_json_file(SAVE_FILE, state)
    save_json_file(HISTORY_FILE, history)


def detect_intent(user_input):
    text = user_input.lower().strip()

    if text in {"exit", "quit", "dal"}:
        return "exit"

    if text in {"help", "ndihme"}:
        return "help"

    if text.startswith("emri:"):
        return "set_name"

    if text in {"status", "profili"}:
        return "status"

    if text in {"mision", "mision i ri", "nis mision"}:
        return "new_mission"

    if text.startswith("pergjigje:"):
        return "mission_answer"

    if text in {"quiz", "pyetje"}:
        return "quiz"

    if text.startswith("quiz:"):
        return "quiz_answer"

    if text in {"inventar", "inventory"}:
        return "inventory"

    if text in {"dyqan", "shop"}:
        return "shop"

    if text.startswith("blej:"):
        return "buy"

    if text in {"pushim", "pusho"}:
        return "rest"

    if text in {"history", "histori"}:
        return "history"

    return "general"


def add_history(user_input, response):
    history.append(
        {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "input": user_input,
            "intent": response["intent"],
            "tool_used": response["tool_used"],
            "result": response["result"],
        }
    )
    save_game()


def build_response(intent, tool_used, result):
    return {
        "intent": intent,
        "tool_used": tool_used,
        "result": result,
    }


def level_up_if_needed():
    messages = []

    while state["xp"] >= state["level"] * 100:
        state["xp"] -= state["level"] * 100
        state["level"] += 1
        state["energy"] = min(100, state["energy"] + 25)
        messages.append(f"Level up! Tani je level {state['level']}.")

    return messages


def set_name_tool(name):
    clean_name = name.strip()

    if not clean_name:
        return "Shkruaj emrin pas ':'"

    state["player_name"] = clean_name
    save_game()
    return f"Mire se erdhe ne Quest Agent, {clean_name}."


def status_tool():
    name = state["player_name"] or "pa emer"
    mission = state["active_mission"]["title"] if state["active_mission"] else "asnje"

    return (
        f"Lojtari: {name}\n"
        f"Level: {state['level']}\n"
        f"XP: {state['xp']}/{state['level'] * 100}\n"
        f"Energji: {state['energy']}\n"
        f"Coins: {state['coins']}\n"
        f"Mision aktiv: {mission}\n"
        f"Misione te perfunduara: {len(state['completed_missions'])}"
    )


def new_mission_tool():
    if state["active_mission"]:
        return (
            "Ke nje mision aktiv.\n"
            f"{state['active_mission']['title']}: {state['active_mission']['task']}\n"
            "Shkruaj: pergjigje: ..."
        )

    available_missions = [
        mission for mission in MISSIONS if mission["id"] not in state["completed_missions"]
    ]

    if not available_missions:
        return "I ke perfunduar te gjitha misionet. Provo quiz per XP ekstra."

    mission = random.choice(available_missions)
    state["active_mission"] = mission
    state["energy"] = max(0, state["energy"] - 10)
    save_game()

    return (
        f"Mision i ri: {mission['title']}\n"
        f"Tema: {mission['topic']}\n"
        f"Detyra: {mission['task']}\n"
        "Kur te jesh gati shkruaj: pergjigje: ..."
    )


def score_answer(answer):
    words = answer.lower().split()
    keywords = {
        "function": ["funksion", "def", "kthen", "parametra"],
        "json": ["json", "file", "te dhena", "ruajtje"],
        "agent": ["intent", "tool", "input", "veprim"],
        "workflow": ["hap", "plan", "radhe", "qellim"],
    }

    joined_answer = " ".join(words)
    points = len(words)

    for keyword_group in keywords.values():
        for keyword in keyword_group:
            if keyword in joined_answer:
                points += 5

    return points


def mission_answer_tool(answer):
    if not state["active_mission"]:
        return "Nuk ke mision aktiv. Shkruaj 'mision' per te nisur nje."

    clean_answer = answer.strip()

    if not clean_answer:
        return "Pergjigjja eshte bosh. Shkruaj dicka pas ':'"

    points = score_answer(clean_answer)
    mission = state["active_mission"]

    if points < 12:
        return (
            "Pergjigjja eshte pak e shkurter.\n"
            f"Provo perseri per misionin: {mission['task']}"
        )

    state["xp"] += mission["reward_xp"]
    state["coins"] += mission["reward_coins"]
    state["inventory"].append(mission["item"])
    state["completed_missions"].append(mission["id"])
    state["active_mission"] = None

    messages = [
        f"Misioni u perfundua: {mission['title']}",
        f"+{mission['reward_xp']} XP",
        f"+{mission['reward_coins']} coins",
        f"Item i ri: {mission['item']}",
    ]
    messages.extend(level_up_if_needed())
    save_game()

    return "\n".join(messages)


def quiz_tool():
    question = random.choice(QUIZ_QUESTIONS)
    state["last_quiz"] = question
    save_game()

    return (
        f"Pyetje: {question['question']}\n"
        f"Hint: {question['hint']}\n"
        "Pergjigju me: quiz: ..."
    )


def quiz_answer_tool(answer):
    question = state.get("last_quiz")

    if not question:
        return "Nuk ka quiz aktiv. Shkruaj 'quiz' per nje pyetje."

    clean_answer = answer.lower().strip()

    if clean_answer == question["answer"]:
        state["xp"] += 20
        state["coins"] += 5
        state.pop("last_quiz", None)
        messages = ["Sakte! +20 XP dhe +5 coins."]
        messages.extend(level_up_if_needed())
        save_game()
        return "\n".join(messages)

    return f"Jo tamam. Hint: {question['hint']}"


def inventory_tool():
    items = state["inventory"]

    if not items:
        return "Inventari eshte bosh."

    return "\n".join(f"- {item}" for item in items)

def shop_tool():
    return (
        "Dyqani:\n"
        "- kafe: 10 coins, rikthen 20 energji\n"
        "- libri: 30 coins, jep 35 XP\n"
        "Bli me: blej: kafe ose blej: libri"
    )

def buy_tool(item):
    clean_item = item.lower().strip()

    if clean_item == "kafe":
        if state["coins"] < 10:
            return "Nuk ke mjaft coins per kafe."
        state["coins"] -= 10
        state["energy"] = min(100, state["energy"] + 20)
        save_game()
        return "Bleve kafe. Energji +20."

    if clean_item == "libri":
        if state["coins"] < 30:
            return "Nuk ke mjaft coins per librin."
        state["coins"] -= 30
        state["xp"] += 35
        messages = ["Bleve librin. +35 XP."]
        messages.extend(level_up_if_needed())
        save_game()
        return "\n".join(messages)

    return "Ky item nuk ekziston ne dyqan."


def rest_tool():
    state["energy"] = min(100, state["energy"] + 30)
    save_game()
    return "Pushove pak. Energji +30."


def history_tool():
    if not history:
        return "Nuk ka ende histori."

    recent_items = history[-5:]
    lines = []

    for index, item in enumerate(recent_items, start=1):
        lines.append(f"{index}. [{item['timestamp']}] {item['input']} -> {item['intent']}")

    return "\n".join(lines)


def help_tool():
    return (
        "Komandat:\n"
        "- emri: Arianit\n"
        "- status\n"
        "- mision\n"
        "- pergjigje: funksioni merr input dhe kthen rezultat\n"
        "- quiz\n"
        "- quiz: json\n"
        "- inventar\n"
        "- dyqan\n"
        "- blej: kafe\n"
        "- pushim\n"
        "- history\n"
        "- exit"
    )


def agent_response(user_input):
    intent = detect_intent(user_input)

    if intent == "exit":
        response = build_response(intent, None, "Duke e mbyllur Quest Agent. Shihemi ne misionin tjeter!")
    elif intent == "help":
        response = build_response(intent, None, help_tool())
    elif intent == "set_name":
        name = user_input.split(":", 1)[1]
        response = build_response(intent, "set_name_tool", set_name_tool(name))
    elif intent == "status":
        response = build_response(intent, "status_tool", status_tool())
    elif intent == "new_mission":
        response = build_response(intent, "new_mission_tool", new_mission_tool())
    elif intent == "mission_answer":
        answer = user_input.split(":", 1)[1]
        response = build_response(intent, "mission_answer_tool", mission_answer_tool(answer))
    elif intent == "quiz":
        response = build_response(intent, "quiz_tool", quiz_tool())
    elif intent == "quiz_answer":
        answer = user_input.split(":", 1)[1]
        response = build_response(intent, "quiz_answer_tool", quiz_answer_tool(answer))
    elif intent == "inventory":
        response = build_response(intent, "inventory_tool", inventory_tool())
    elif intent == "shop":
        response = build_response(intent, "shop_tool", shop_tool())
    elif intent == "buy":
        item = user_input.split(":", 1)[1]
        response = build_response(intent, "buy_tool", buy_tool(item))
    elif intent == "rest":
        response = build_response(intent, "rest_tool", rest_tool())
    elif intent == "history":
        response = build_response(intent, "history_tool", history_tool())
    else:
        response = build_response(
            intent,
            None,
            "Nuk e kuptova kerkesen. Shkruaj 'help' per komandat.",
        )

    add_history(user_input, response)
    return response


def print_response(response):
    print("\n--- Quest Agent ---")
    print(f"Intent: {response['intent']}")
    print(f"Tool: {response['tool_used']}")
    print(f"Rezultati:\n{response['result']}")
    print("-" * 35)


class QuestAgentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Quest Agent")
        self.root.geometry("1120x720")
        self.root.minsize(980, 640)
        self.root.configure(bg="#101820")

        self.colors = {
            "bg": "#101820",
            "panel": "#17242f",
            "panel_light": "#203241",
            "accent": "#2dd4bf",
            "accent_dark": "#14b8a6",
            "gold": "#f8c537",
            "text": "#eef6f7",
            "muted": "#9fb3bd",
            "danger": "#fb7185",
            "input": "#0d151d",
        }

        self.stat_vars = {
            "name": tk.StringVar(),
            "level": tk.StringVar(),
            "xp": tk.StringVar(),
            "energy": tk.StringVar(),
            "coins": tk.StringVar(),
            "mission": tk.StringVar(),
            "completed": tk.StringVar(),
        }
        self.input_var = tk.StringVar()

        self.setup_styles()
        self.build_layout()
        self.update_dashboard()
        self.add_agent_message(
            "Mire se erdhe ne Quest Agent.\n"
            "Zgjidh nje veprim nga butonat ose shkruaj komanden tende poshte."
        )

        if not state["player_name"]:
            self.open_name_dialog()

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use("clam")
        self.style.configure(
            "TFrame",
            background=self.colors["bg"],
        )
        self.style.configure(
            "Panel.TFrame",
            background=self.colors["panel"],
        )
        self.style.configure(
            "Card.TFrame",
            background=self.colors["panel_light"],
        )
        self.style.configure(
            "Title.TLabel",
            background=self.colors["panel"],
            foreground=self.colors["text"],
            font=("Segoe UI", 22, "bold"),
        )
        self.style.configure(
            "Subtitle.TLabel",
            background=self.colors["panel"],
            foreground=self.colors["muted"],
            font=("Segoe UI", 10),
        )
        self.style.configure(
            "CardTitle.TLabel",
            background=self.colors["panel_light"],
            foreground=self.colors["muted"],
            font=("Segoe UI", 9, "bold"),
        )
        self.style.configure(
            "CardValue.TLabel",
            background=self.colors["panel_light"],
            foreground=self.colors["text"],
            font=("Segoe UI", 15, "bold"),
        )
        self.style.configure(
            "Accent.TButton",
            background=self.colors["accent"],
            foreground="#06201c",
            borderwidth=0,
            focusthickness=0,
            font=("Segoe UI", 10, "bold"),
            padding=(14, 10),
        )
        self.style.map(
            "Accent.TButton",
            background=[("active", self.colors["accent_dark"])],
        )
        self.style.configure(
            "Ghost.TButton",
            background=self.colors["panel_light"],
            foreground=self.colors["text"],
            borderwidth=0,
            focusthickness=0,
            font=("Segoe UI", 10),
            padding=(12, 9),
        )
        self.style.map(
            "Ghost.TButton",
            background=[("active", "#2a4154")],
        )
        self.style.configure(
            "Horizontal.TProgressbar",
            background=self.colors["accent"],
            troughcolor="#0b1219",
            bordercolor="#0b1219",
            lightcolor=self.colors["accent"],
            darkcolor=self.colors["accent"],
        )

    def build_layout(self):
        self.root.columnconfigure(0, weight=0)
        self.root.columnconfigure(1, weight=1)
        self.root.rowconfigure(0, weight=1)

        self.sidebar = ttk.Frame(self.root, style="Panel.TFrame", padding=22)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        self.sidebar.columnconfigure(0, weight=1)

        ttk.Label(self.sidebar, text="Quest Agent", style="Title.TLabel").grid(
            row=0, column=0, sticky="w"
        )
        ttk.Label(
            self.sidebar,
            text="Misione, quiz, XP dhe progres ne JSON",
            style="Subtitle.TLabel",
        ).grid(row=1, column=0, sticky="w", pady=(4, 18))

        self.build_profile_cards()
        self.build_action_buttons()

        main_area = ttk.Frame(self.root, padding=(22, 22, 22, 18))
        main_area.grid(row=0, column=1, sticky="nsew")
        main_area.columnconfigure(0, weight=1)
        main_area.rowconfigure(1, weight=1)

        self.build_mission_banner(main_area)
        self.build_chat(main_area)
        self.build_input_bar(main_area)

    def build_profile_cards(self):
        cards = ttk.Frame(self.sidebar, style="Panel.TFrame")
        cards.grid(row=2, column=0, sticky="ew")
        cards.columnconfigure(0, weight=1)
        cards.columnconfigure(1, weight=1)

        card_data = [
            ("Lojtari", self.stat_vars["name"]),
            ("Level", self.stat_vars["level"]),
            ("XP", self.stat_vars["xp"]),
            ("Energji", self.stat_vars["energy"]),
            ("Coins", self.stat_vars["coins"]),
            ("Misione", self.stat_vars["completed"]),
        ]

        for index, (title, var) in enumerate(card_data):
            row = index // 2
            column = index % 2
            card = ttk.Frame(cards, style="Card.TFrame", padding=12)
            card.grid(row=row, column=column, sticky="nsew", padx=5, pady=5)
            ttk.Label(card, text=title.upper(), style="CardTitle.TLabel").pack(
                anchor="w"
            )
            ttk.Label(card, textvariable=var, style="CardValue.TLabel").pack(
                anchor="w", pady=(4, 0)
            )

        ttk.Label(
            self.sidebar,
            text="XP per level",
            style="Subtitle.TLabel",
        ).grid(row=3, column=0, sticky="w", pady=(18, 6))
        self.xp_progress = ttk.Progressbar(
            self.sidebar,
            mode="determinate",
            style="Horizontal.TProgressbar",
        )
        self.xp_progress.grid(row=4, column=0, sticky="ew")

        ttk.Label(
            self.sidebar,
            text="Energji",
            style="Subtitle.TLabel",
        ).grid(row=5, column=0, sticky="w", pady=(14, 6))
        self.energy_progress = ttk.Progressbar(
            self.sidebar,
            mode="determinate",
            maximum=100,
            style="Horizontal.TProgressbar",
        )
        self.energy_progress.grid(row=6, column=0, sticky="ew")

    def build_action_buttons(self):
        actions = ttk.Frame(self.sidebar, style="Panel.TFrame")
        actions.grid(row=7, column=0, sticky="ew", pady=(22, 0))
        actions.columnconfigure(0, weight=1)
        actions.columnconfigure(1, weight=1)

        buttons = [
            ("Status", "status"),
            ("Mision", "mision"),
            ("Quiz", "quiz"),
            ("Inventar", "inventar"),
            ("Dyqan", "dyqan"),
            ("Pushim", "pushim"),
            ("Histori", "history"),
            ("Ndihme", "help"),
        ]

        for index, (label, command) in enumerate(buttons):
            ttk.Button(
                actions,
                text=label,
                style="Ghost.TButton",
                command=lambda value=command: self.send_command(value),
            ).grid(
                row=index // 2,
                column=index % 2,
                sticky="ew",
                padx=5,
                pady=5,
            )

        ttk.Button(
            self.sidebar,
            text="Ndrysho emrin",
            style="Accent.TButton",
            command=self.open_name_dialog,
        ).grid(row=8, column=0, sticky="ew", pady=(18, 0))

    def build_mission_banner(self, parent):
        banner = ttk.Frame(parent, style="Panel.TFrame", padding=18)
        banner.grid(row=0, column=0, sticky="ew", pady=(0, 16))
        banner.columnconfigure(0, weight=1)

        ttk.Label(
            banner,
            text="Misioni aktiv",
            style="Subtitle.TLabel",
        ).grid(row=0, column=0, sticky="w")
        mission_label = ttk.Label(
            banner,
            textvariable=self.stat_vars["mission"],
            style="Title.TLabel",
            wraplength=680,
        )
        mission_label.grid(row=1, column=0, sticky="w", pady=(5, 0))
        ttk.Button(
            banner,
            text="Pergjigju",
            style="Accent.TButton",
            command=self.prepare_answer,
        ).grid(row=0, column=1, rowspan=2, sticky="e", padx=(18, 0))

    def build_chat(self, parent):
        chat_frame = ttk.Frame(parent, style="Panel.TFrame", padding=12)
        chat_frame.grid(row=1, column=0, sticky="nsew")
        chat_frame.columnconfigure(0, weight=1)
        chat_frame.rowconfigure(0, weight=1)

        self.chat = ScrolledText(
            chat_frame,
            bg="#0d151d",
            fg=self.colors["text"],
            insertbackground=self.colors["text"],
            relief="flat",
            borderwidth=0,
            padx=18,
            pady=16,
            font=("Segoe UI", 11),
            wrap="word",
        )
        self.chat.grid(row=0, column=0, sticky="nsew")
        self.chat.tag_configure(
            "user",
            foreground=self.colors["accent"],
            font=("Segoe UI", 11, "bold"),
            spacing1=10,
        )
        self.chat.tag_configure(
            "agent",
            foreground=self.colors["text"],
            font=("Segoe UI", 11, "bold"),
            spacing1=10,
        )
        self.chat.tag_configure("meta", foreground=self.colors["muted"])
        self.chat.configure(state="disabled")

    def build_input_bar(self, parent):
        input_bar = ttk.Frame(parent)
        input_bar.grid(row=2, column=0, sticky="ew", pady=(16, 0))
        input_bar.columnconfigure(0, weight=1)

        self.entry = tk.Entry(
            input_bar,
            textvariable=self.input_var,
            bg=self.colors["input"],
            fg=self.colors["text"],
            insertbackground=self.colors["text"],
            relief="flat",
            font=("Segoe UI", 12),
        )
        self.entry.grid(row=0, column=0, sticky="ew", ipady=13)
        self.entry.bind("<Return>", lambda event: self.send_from_input())

        ttk.Button(
            input_bar,
            text="Dergo",
            style="Accent.TButton",
            command=self.send_from_input,
        ).grid(row=0, column=1, sticky="e", padx=(12, 0))

    def update_dashboard(self):
        name = state["player_name"] or "Pa emer"
        xp_goal = max(1, state["level"] * 100)
        mission = state["active_mission"]
        mission_text = (
            f"{mission['title']} - {mission['task']}" if mission else "Nuk ka mision aktiv"
        )

        self.stat_vars["name"].set(name)
        self.stat_vars["level"].set(str(state["level"]))
        self.stat_vars["xp"].set(f"{state['xp']}/{xp_goal}")
        self.stat_vars["energy"].set(f"{state['energy']}%")
        self.stat_vars["coins"].set(str(state["coins"]))
        self.stat_vars["completed"].set(str(len(state["completed_missions"])))
        self.stat_vars["mission"].set(mission_text)
        self.xp_progress.configure(maximum=xp_goal, value=state["xp"])
        self.energy_progress.configure(value=state["energy"])

    def add_chat_text(self, title, text, title_tag):
        self.chat.configure(state="normal")
        self.chat.insert("end", f"{title}\n", title_tag)
        self.chat.insert("end", f"{text}\n\n")
        self.chat.see("end")
        self.chat.configure(state="disabled")

    def add_user_message(self, text):
        self.add_chat_text("Ti", text, "user")

    def add_agent_message(self, text, response=None):
        if response:
            meta = f"Intent: {response['intent']} | Tool: {response['tool_used'] or 'asnje'}"
            text = f"{text}\n\n{meta}"
        self.add_chat_text("Quest Agent", text, "agent")

    def send_from_input(self):
        command = self.input_var.get().strip()
        if not command:
            messagebox.showinfo("Quest Agent", "Shkruaj nje komande ose zgjidh nje buton.")
            return

        self.input_var.set("")
        self.send_command(command)

    def send_command(self, command):
        self.add_user_message(command)
        response = agent_response(command)
        self.add_agent_message(response["result"], response)
        self.update_dashboard()

        if response["intent"] == "exit":
            self.root.after(500, self.root.destroy)

    def prepare_answer(self):
        if state["active_mission"]:
            self.input_var.set("pergjigje: ")
        elif state.get("last_quiz"):
            self.input_var.set("quiz: ")
        else:
            self.input_var.set("mision")
        self.entry.focus_set()
        self.entry.icursor("end")

    def open_name_dialog(self):
        dialog = tk.Toplevel(self.root)
        dialog.title("Emri i lojtarit")
        dialog.geometry("360x170")
        dialog.configure(bg=self.colors["panel"])
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()

        tk.Label(
            dialog,
            text="Si quhesh?",
            bg=self.colors["panel"],
            fg=self.colors["text"],
            font=("Segoe UI", 16, "bold"),
        ).pack(anchor="w", padx=22, pady=(20, 6))
        name_var = tk.StringVar(value=state["player_name"])
        name_entry = tk.Entry(
            dialog,
            textvariable=name_var,
            bg=self.colors["input"],
            fg=self.colors["text"],
            insertbackground=self.colors["text"],
            relief="flat",
            font=("Segoe UI", 12),
        )
        name_entry.pack(fill="x", padx=22, ipady=9)

        def save_name():
            name = name_var.get().strip()
            if not name:
                messagebox.showinfo("Quest Agent", "Shkruaj nje emer.")
                return
            response = agent_response(f"emri: {name}")
            self.add_agent_message(response["result"], response)
            self.update_dashboard()
            dialog.destroy()

        ttk.Button(
            dialog,
            text="Ruaj",
            style="Accent.TButton",
            command=save_name,
        ).pack(anchor="e", padx=22, pady=18)

        name_entry.focus_set()
        name_entry.bind("<Return>", lambda event: save_name())


def main_cli():
    load_game()
    print("Quest Agent u nis.")
    print("Shkruaj 'help' per komandat.")

    if not state["player_name"]:
        print("Fillo me: emri: emri yt")

    while True:
        user_input = input("\nShkruaj kerkesen tende: ").strip()

        if not user_input:
            print("Te lutem shkruaj nje kerkese.")
            continue

        response = agent_response(user_input)
        print_response(response)

        if response["intent"] == "exit":
            break


def main():
    load_game()

    if len(sys.argv) > 1 and sys.argv[1].lower() in {"--cli", "cli"}:
        main_cli()
        return

    root = tk.Tk()
    app = QuestAgentApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
