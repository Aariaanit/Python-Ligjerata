import json
import tkinter as tk
from datetime import datetime
from pathlib import Path
from tkinter import messagebox, ttk


BASE_DIR = Path(__file__).resolve().parents[1]
HISTORY_FILE = BASE_DIR / "history.json"
NOTES_FILE = BASE_DIR / "notes.json"


def load_json_file(file_path):
    if not file_path.exists():
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
            if isinstance(data, list):
                return data
    except json.JSONDecodeError:
        return []

    return []


def save_json_file(file_path, data):
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)


def normalize_notes(saved_notes):
    normalized_notes = []

    for note in saved_notes:
        if not isinstance(note, dict):
            continue

        normalized_notes.append(
            {
                "text": note.get("text", ""),
                "created_at": note.get("created_at", note.get("saved_at", "")),
                "done": note.get("done", False),
            }
        )

    return normalized_notes


history = load_json_file(HISTORY_FILE)
notes = normalize_notes(load_json_file(NOTES_FILE))


def detect_intent(user_input):
    text = user_input.lower().strip()

    if text in {"exit", "quit", "dal"}:
        return "exit"

    if text in {"help", "ndihme"}:
        return "help"

    if text.startswith("shto detyre:") or text.startswith("ruaj shenim:"):
        return "add_task"

    if text in {"shfaq detyrat", "shfaq shenimet"}:
        return "show_tasks"

    if text.startswith("planifiko:"):
        return "plan"

    if text.startswith("kontrollo tekstin:"):
        return "check_text"

    if text.startswith("llogarit"):
        return "math"

    return "general"


def calculator_tool(expression):
    allowed_chars = "0123456789+-*/(). "

    if not all(char in allowed_chars for char in expression):
        return "Shprehja permban karaktere qe nuk lejohen."

    try:
        return eval(expression, {"__builtins__": {}}, {})
    except Exception as error:
        return f"Gabim ne llogaritje: {error}"


def add_note_tool(note_text):
    clean_note = note_text.strip()

    if not clean_note:
        return "Shenimi eshte bosh. Shkruaj dicka pas ':'"

    notes.append(
        {
            "text": clean_note,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "done": False,
        }
    )
    save_json_file(NOTES_FILE, notes)
    return f"Shenimi u ruajt: {clean_note}"


def show_notes_tool():
    if not notes:
        return "Nuk ka ende shenime."

    lines = []
    for index, note in enumerate(notes, start=1):
        status = "DONE" if note["done"] else "TODO"
        lines.append(f"{index}. [{status}] {note['text']} ({note['created_at']})")

    return "\n".join(lines)


def planner_tool(goal):
    clean_goal = goal.strip()

    if not clean_goal:
        return "Shkruaj nje qellim pas ':'"

    steps = [
        f"Percakto qellimin: {clean_goal}",
        "Ndaje qellimin ne hapa te vegjel.",
        "Zgjidh tool-in ose veprimin per secilin hap.",
        "Ekzekuto hapat me radhe.",
        "Kontrollo rezultatin dhe permireso nese duhet.",
    ]

    return "\n".join(f"{index}. {step}" for index, step in enumerate(steps, start=1))


def text_checker_tool(text):
    words = text.split()
    character_count = len(text)
    word_count = len(words)

    if word_count == 0:
        return "Teksti eshte bosh."

    average_word_length = character_count / word_count

    return (
        f"Numri i fjaleve: {word_count}\n"
        f"Numri i karaktereve: {character_count}\n"
        f"Gjatesia mesatare e fjales: {average_word_length:.1f}"
    )


def add_to_history(user_input, response):
    history.append(
        {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "input": user_input,
            "response": response,
        }
    )
    save_json_file(HISTORY_FILE, history)


def build_response(intent, tool_used, result, plan=None):
    return {
        "intent": intent,
        "tool_used": tool_used,
        "plan": plan or [],
        "result": result,
    }


def agent_response(user_input):
    intent = detect_intent(user_input)

    if intent == "exit":
        response = build_response(
            intent,
            None,
            "Duke e mbyllur Workflow Agent. Suksese ne ushtrime!",
        )
    elif intent == "help":
        response = build_response(
            intent,
            None,
            (
                "Provo keto komanda:\n"
                "- planifiko: meso Python per provim\n"
                "- shto detyre: ushtro funksionet\n"
                "- ruaj shenim: perserit AI Agents\n"
                "- shfaq detyrat\n"
                "- shfaq shenimet\n"
                "- kontrollo tekstin: Une po mesoj AI Agents\n"
                "- llogarit 25 * 4\n"
                "- history\n"
                "- exit"
            ),
        )
    elif intent == "add_task":
        task_text = user_input.split(":", 1)[1]
        response = build_response(
            intent,
            "add_note_tool",
            add_note_tool(task_text),
            ["Lexo tekstin pas ':'", "Ruaje shenimin ne notes.json", "Kthe konfirmim"],
        )
    elif intent == "show_tasks":
        response = build_response(
            intent,
            "show_notes_tool",
            show_notes_tool(),
            ["Lexo notes.json", "Formatizo listen", "Shfaq rezultatin"],
        )
    elif intent == "plan":
        goal = user_input.split(":", 1)[1]
        response = build_response(
            intent,
            "planner_tool",
            planner_tool(goal),
            ["Merr qellimin", "Krijo hapa", "Kthe planin final"],
        )
    elif intent == "check_text":
        text = user_input.split(":", 1)[1].strip()
        response = build_response(
            intent,
            "text_checker_tool",
            text_checker_tool(text),
            ["Lexo tekstin", "Numero fjalet", "Llogarit statistika"],
        )
    elif intent == "math":
        expression = user_input.lower().replace("llogarit", "").strip()
        response = build_response(
            intent,
            "calculator_tool",
            calculator_tool(expression),
            ["Nxirr shprehjen matematike", "Verifiko karakteret", "Llogarit rezultatin"],
        )
    else:
        response = build_response(
            intent,
            None,
            "Nuk e kuptova kerkesen. Shkruaj 'help' per komandat.",
        )

    add_to_history(user_input, response)
    return response


def format_response(response):
    lines = [
        "--- Workflow Agent ---",
        f"Intent: {response['intent']}",
        f"Tool: {response['tool_used']}",
    ]

    if response["plan"]:
        lines.append("")
        lines.append("Plani:")
        for index, step in enumerate(response["plan"], start=1):
            lines.append(f"{index}. {step}")

    lines.append("")
    lines.append("Rezultati:")
    lines.append(str(response["result"]))
    return "\n".join(lines)


def format_history():
    if not history:
        return "Nuk ka ende histori."

    lines = ["--- History ---"]
    for index, item in enumerate(history, start=1):
        response = item.get("response", {})
        lines.append(f"{index}. [{item.get('timestamp', '')}] {item.get('input', '')}")
        lines.append(f"   Intent: {response.get('intent')}")
        lines.append(f"   Tool: {response.get('tool_used')}")

    return "\n".join(lines)


def print_response(response):
    print("\n" + format_response(response))
    print("-" * 35)


def print_history():
    print("\n" + format_history())


class WorkflowAgentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Workflow Agent")
        self.root.geometry("900x620")
        self.root.minsize(760, 520)

        self.colors = {
            "bg": "#f4f7fb",
            "panel": "#ffffff",
            "primary": "#2563eb",
            "primary_dark": "#1d4ed8",
            "text": "#1f2937",
            "muted": "#64748b",
            "border": "#d8e0ec",
        }

        self.root.configure(bg=self.colors["bg"])
        self.setup_style()
        self.build_interface()

    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TFrame", background=self.colors["bg"])
        style.configure("Panel.TFrame", background=self.colors["panel"])
        style.configure(
            "TLabel",
            background=self.colors["bg"],
            foreground=self.colors["text"],
            font=("Segoe UI", 10),
        )
        style.configure(
            "Title.TLabel",
            background=self.colors["bg"],
            foreground=self.colors["text"],
            font=("Segoe UI", 22, "bold"),
        )
        style.configure(
            "Muted.TLabel",
            background=self.colors["bg"],
            foreground=self.colors["muted"],
            font=("Segoe UI", 10),
        )
        style.configure("TButton", font=("Segoe UI", 10), padding=(12, 8))
        style.configure(
            "Accent.TButton",
            background=self.colors["primary"],
            foreground="#ffffff",
        )
        style.map(
            "Accent.TButton",
            background=[("active", self.colors["primary_dark"])],
            foreground=[("active", "#ffffff")],
        )

    def build_interface(self):
        container = ttk.Frame(self.root, padding=22)
        container.pack(fill="both", expand=True)

        header = ttk.Frame(container)
        header.pack(fill="x", pady=(0, 18))

        ttk.Label(header, text="Workflow Agent", style="Title.TLabel").pack(anchor="w")
        ttk.Label(
            header,
            text="Shkruaj nje kerkese, zgjidh nje shembull, ose kontrollo historine.",
            style="Muted.TLabel",
        ).pack(anchor="w", pady=(4, 0))

        main = ttk.Frame(container)
        main.pack(fill="both", expand=True)
        main.columnconfigure(0, weight=3)
        main.columnconfigure(1, weight=1)
        main.rowconfigure(0, weight=1)

        self.build_chat_panel(main)
        self.build_side_panel(main)

    def build_chat_panel(self, parent):
        panel = ttk.Frame(parent, style="Panel.TFrame", padding=16)
        panel.grid(row=0, column=0, sticky="nsew", padx=(0, 14))
        panel.rowconfigure(1, weight=1)
        panel.columnconfigure(0, weight=1)

        ttk.Label(
            panel,
            text="Kerkesa",
            background=self.colors["panel"],
            foreground=self.colors["text"],
            font=("Segoe UI", 11, "bold"),
        ).grid(row=0, column=0, sticky="w")

        self.output_text = tk.Text(
            panel,
            wrap="word",
            bg="#f8fafc",
            fg=self.colors["text"],
            relief="solid",
            bd=1,
            highlightthickness=1,
            highlightbackground=self.colors["border"],
            font=("Consolas", 10),
            padx=12,
            pady=12,
        )
        self.output_text.grid(row=1, column=0, sticky="nsew", pady=10)
        self.output_text.insert(
            "1.0",
            "Mire se erdhe!\n\nProvo: planifiko: meso Python per provim",
        )
        self.output_text.configure(state="disabled")

        input_frame = ttk.Frame(panel, style="Panel.TFrame")
        input_frame.grid(row=2, column=0, sticky="ew")
        input_frame.columnconfigure(0, weight=1)

        self.input_entry = ttk.Entry(input_frame, font=("Segoe UI", 11))
        self.input_entry.grid(row=0, column=0, sticky="ew", padx=(0, 10), ipady=6)
        self.input_entry.bind("<Return>", lambda event: self.run_agent())
        self.input_entry.focus()

        ttk.Button(
            input_frame,
            text="Dergo",
            style="Accent.TButton",
            command=self.run_agent,
        ).grid(row=0, column=1)

    def build_side_panel(self, parent):
        panel = ttk.Frame(parent, style="Panel.TFrame", padding=16)
        panel.grid(row=0, column=1, sticky="nsew")
        panel.columnconfigure(0, weight=1)

        ttk.Label(
            panel,
            text="Komanda te shpejta",
            background=self.colors["panel"],
            foreground=self.colors["text"],
            font=("Segoe UI", 11, "bold"),
        ).grid(row=0, column=0, sticky="w", pady=(0, 10))

        commands = [
            ("Planifiko", "planifiko: meso Python dhe AI Agents"),
            ("Shto detyre", "shto detyre: ushtro funksionet"),
            ("Shfaq detyrat", "shfaq detyrat"),
            ("Kontrollo tekstin", "kontrollo tekstin: Une po mesoj AI Agents"),
            ("Llogarit", "llogarit 25 * 4"),
            ("Ndihme", "help"),
        ]

        for row, (label, command) in enumerate(commands, start=1):
            ttk.Button(
                panel,
                text=label,
                command=lambda value=command: self.use_command(value),
            ).grid(row=row, column=0, sticky="ew", pady=4)

        ttk.Separator(panel).grid(
            row=len(commands) + 1,
            column=0,
            sticky="ew",
            pady=14,
        )

        ttk.Button(panel, text="History", command=self.show_history).grid(
            row=len(commands) + 2,
            column=0,
            sticky="ew",
            pady=4,
        )
        ttk.Button(panel, text="Pastro ekranin", command=self.clear_output).grid(
            row=len(commands) + 3,
            column=0,
            sticky="ew",
            pady=4,
        )
        ttk.Button(panel, text="Mbyll", command=self.root.destroy).grid(
            row=len(commands) + 4,
            column=0,
            sticky="ew",
            pady=4,
        )

    def use_command(self, command):
        self.input_entry.delete(0, tk.END)
        self.input_entry.insert(0, command)
        self.run_agent()

    def run_agent(self):
        user_input = self.input_entry.get().strip()

        if not user_input:
            messagebox.showinfo("Workflow Agent", "Te lutem shkruaj nje kerkese.")
            return

        if user_input.lower() == "history":
            self.show_history()
            self.input_entry.delete(0, tk.END)
            return

        response = agent_response(user_input)
        self.show_output(format_response(response))
        self.input_entry.delete(0, tk.END)

        if response["intent"] == "exit":
            self.root.after(700, self.root.destroy)

    def show_history(self):
        self.show_output(format_history())

    def clear_output(self):
        self.show_output("")

    def show_output(self, text):
        self.output_text.configure(state="normal")
        self.output_text.delete("1.0", tk.END)
        self.output_text.insert("1.0", text)
        self.output_text.configure(state="disabled")


def main_cli():
    print("Workflow Agent u nis.")
    print("Shkruaj 'help' per komandat.")

    while True:
        user_input = input("\nShkruaj kerkesen tende: ").strip()

        if not user_input:
            print("Te lutem shkruaj nje kerkese.")
            continue

        if user_input.lower() == "history":
            print_history()
            continue

        response = agent_response(user_input)
        print_response(response)

        if response["intent"] == "exit":
            break


def main():
    root = tk.Tk()
    WorkflowAgentApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
