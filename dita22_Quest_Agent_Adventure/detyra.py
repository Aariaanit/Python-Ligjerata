import json
import random
from datetime import datetime
from difflib import get_close_matches
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
SAVE_FILE = BASE_DIR / "detyra_save.json"
HISTORY_FILE = BASE_DIR / "detyra_history.json"


LOCATIONS = {
    "kampi": {
        "title": "Kampi i Koduesit",
        "description": "Vendi ku pushon dhe planifikon aventuren.",
        "energy_cost": 0,
    },
    "pylli": {
        "title": "Pylli i Loop-ave",
        "description": "Vend per ushtrime me for loop dhe while loop.",
        "energy_cost": 8,
    },
    "arkiva": {
        "title": "Arkiva JSON",
        "description": "Vend per ruajtje, load dhe file JSON.",
        "energy_cost": 10,
    },
    "laboratori": {
        "title": "Laboratori i Agentit",
        "description": "Vend per intent, tools dhe workflow.",
        "energy_cost": 12,
    },
    "kulla": {
        "title": "Kulla e Algoritmeve",
        "description": "Vend per sfida me logjike dhe algoritme.",
        "energy_cost": 15,
    },
}


MISSIONS = [
    {
        "id": "loop_path",
        "title": "Shtegu i Loop-ave",
        "location": "pylli",
        "topic": "Loops",
        "task": "Shpjego kur perdoret for loop dhe kur while loop.",
        "keywords": ["for", "while", "perserit", "kusht", "liste"],
        "reward_xp": 45,
        "reward_coins": 14,
        "item": "loop_compass",
    },
    {
        "id": "json_memory",
        "title": "Memoria e Arkives",
        "location": "arkiva",
        "topic": "JSON",
        "task": "Trego pse JSON eshte i dobishem per save files.",
        "keywords": ["json", "file", "ruajt", "te dhena", "load"],
        "reward_xp": 55,
        "reward_coins": 18,
        "item": "memory_crystal",
    },
    {
        "id": "intent_decoder",
        "title": "Dekoderi i Intent-it",
        "location": "laboratori",
        "topic": "Agents",
        "task": "Shpjego dallimin mes intent-it dhe tool-it.",
        "keywords": ["intent", "tool", "input", "qellim", "veprim"],
        "reward_xp": 65,
        "reward_coins": 22,
        "item": "intent_decoder",
    },
    {
        "id": "algorithm_tower",
        "title": "Kulla e Algoritmeve",
        "location": "kulla",
        "topic": "Algorithms",
        "task": "Shpjego cfare eshte algoritmi me nje shembull te thjeshte.",
        "keywords": ["algoritm", "hapa", "zgjidh", "problem", "shembull"],
        "reward_xp": 80,
        "reward_coins": 30,
        "item": "algorithm_badge",
    },
]


QUIZ_QUESTIONS = [
    {
        "question": "Cili keyword krijon funksion ne Python?",
        "answer": "def",
        "hint": "Perdoret para emrit te funksionit.",
    },
    {
        "question": "Cili format perdoret shpesh per ruajtje ne file?",
        "answer": "json",
        "hint": "Ky projekt ruan save dhe history me kete format.",
    },
    {
        "question": "Cili loop punon derisa nje kusht eshte True?",
        "answer": "while",
        "hint": "E ke perdorur te dita5.",
    },
]


SHOP_ITEMS = {
    "kafe": {
        "price": 10,
        "description": "rikthen 25 energji",
        "kind": "energy",
        "amount": 25,
    },
    "libri": {
        "price": 30,
        "description": "jep 40 XP",
        "kind": "xp",
        "amount": 40,
    },
    "usb": {
        "price": 20,
        "description": "shton usb_drive ne inventar",
        "kind": "item",
        "item": "usb_drive",
    },
}


COMMANDS = [
    "help",
    "emri:",
    "status",
    "harta",
    "shko:",
    "mision",
    "pergjigje:",
    "quiz",
    "quiz:",
    "statistika",
    "badges",
    "inventar",
    "dyqan",
    "blej:",
    "pushim",
    "history",
    "exit",
]


history = []
state = {}


def create_default_state():
    return {
        "player_name": "",
        "level": 1,
        "xp": 0,
        "energy": 100,
        "coins": 35,
        "location": "kampi",
        "inventory": ["notebook"],
        "badges": [],
        "completed_missions": [],
        "active_mission": None,
        "last_quiz": None,
        "stats": {
            "commands": 0,
            "missions_completed": 0,
            "quizzes_won": 0,
            "travels": 0,
        },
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

    state = create_default_state()
    saved_state = load_json_file(SAVE_FILE, create_default_state())
    state.update(saved_state)

    default_stats = create_default_state()["stats"]
    state.setdefault("stats", default_stats)
    for key, value in default_stats.items():
        state["stats"].setdefault(key, value)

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
    if text in {"harta", "map"}:
        return "map"
    if text.startswith("shko:"):
        return "travel"
    if text in {"mision", "mision i ri", "nis mision"}:
        return "new_mission"
    if text.startswith("pergjigje:"):
        return "mission_answer"
    if text in {"quiz", "pyetje"}:
        return "quiz"
    if text.startswith("quiz:"):
        return "quiz_answer"
    if text in {"statistika", "stats"}:
        return "statistics"
    if text in {"badges", "achievements", "medalje"}:
        return "badges"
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


def build_response(intent, tool_used, result):
    return {
        "intent": intent,
        "tool_used": tool_used,
        "result": result,
    }


def add_history(user_input, response):
    state["stats"]["commands"] += 1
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


def add_badge(badge):
    if badge in state["badges"]:
        return None

    state["badges"].append(badge)
    return f"Achievement i ri: {badge}"


def level_up_if_needed():
    messages = []

    while state["xp"] >= state["level"] * 100:
        state["xp"] -= state["level"] * 100
        state["level"] += 1
        state["energy"] = min(100, state["energy"] + 30)
        messages.append(f"Level up! Tani je level {state['level']}.")

    return messages


def check_achievements():
    messages = []

    if state["stats"]["missions_completed"] >= 3:
        badge_message = add_badge("mission_master")
        if badge_message:
            messages.append(badge_message)

    if len(state["inventory"]) >= 5:
        badge_message = add_badge("collector")
        if badge_message:
            messages.append(badge_message)

    if state["energy"] == 100 and len(state["badges"]) >= 2:
        badge_message = add_badge("energy_saver")
        if badge_message:
            messages.append(badge_message)

    return messages


def set_name_tool(name):
    clean_name = name.strip()

    if not clean_name:
        return "Shkruaj emrin pas ':'"

    state["player_name"] = clean_name
    save_game()
    return f"Mire se erdhe, {clean_name}. Aventura fillon nga kampi."


def status_tool():
    mission = state["active_mission"]["title"] if state["active_mission"] else "asnje"

    return (
        f"Lojtari: {state['player_name'] or 'pa emer'}\n"
        f"Lokacioni: {LOCATIONS[state['location']]['title']}\n"
        f"Level: {state['level']}\n"
        f"XP: {state['xp']}/{state['level'] * 100}\n"
        f"Energji: {state['energy']}\n"
        f"Coins: {state['coins']}\n"
        f"Mision aktiv: {mission}\n"
        f"Badges: {len(state['badges'])}"
    )


def map_tool():
    lines = ["Harta:"]

    for key, location in LOCATIONS.items():
        marker = "*" if key == state["location"] else "-"
        lines.append(
            f"{marker} {key}: {location['title']} "
            f"(energji: {location['energy_cost']})"
        )

    lines.append("Udheto me: shko: pylli / shko: arkiva / shko: laboratori / shko: kulla")
    return "\n".join(lines)


def travel_tool(destination):
    clean_destination = destination.lower().strip()

    if clean_destination not in LOCATIONS:
        return "Ky lokacion nuk ekziston. Shkruaj 'harta'."

    if clean_destination == state["location"]:
        return f"Je tashme te {LOCATIONS[clean_destination]['title']}."

    cost = LOCATIONS[clean_destination]["energy_cost"]
    if state["energy"] < cost:
        return "Nuk ke mjaft energji per udhetim. Shkruaj 'pushim'."

    state["location"] = clean_destination
    state["energy"] -= cost
    state["stats"]["travels"] += 1

    messages = [
        f"Udhetove te {LOCATIONS[clean_destination]['title']}.",
        LOCATIONS[clean_destination]["description"],
    ]
    messages.extend(check_achievements())
    save_game()
    return "\n".join(messages)


def new_mission_tool():
    if state["active_mission"]:
        mission = state["active_mission"]
        return (
            "Ke nje mision aktiv.\n"
            f"{mission['title']}: {mission['task']}\n"
            "Shkruaj: pergjigje: ..."
        )

    available_missions = [
        mission
        for mission in MISSIONS
        if mission["location"] == state["location"]
        and mission["id"] not in state["completed_missions"]
    ]

    if not available_missions:
        return "Nuk ka mision te ri ketu. Shkruaj 'harta' dhe shko ne vend tjeter."

    if state["energy"] < 10:
        return "Nuk ke mjaft energji per mision. Shkruaj 'pushim'."

    mission = random.choice(available_missions)
    state["active_mission"] = mission
    state["energy"] -= 10
    save_game()

    return (
        f"Mision i ri: {mission['title']}\n"
        f"Tema: {mission['topic']}\n"
        f"Detyra: {mission['task']}\n"
        "Pergjigju me: pergjigje: ..."
    )


def score_answer(answer, keywords):
    clean_answer = answer.lower()
    points = len(clean_answer.split())

    for keyword in keywords:
        if keyword in clean_answer:
            points += 6

    return points


def mission_answer_tool(answer):
    if not state["active_mission"]:
        return "Nuk ke mision aktiv. Shkruaj 'mision'."

    clean_answer = answer.strip()
    if not clean_answer:
        return "Pergjigjja eshte bosh. Shkruaj dicka pas ':'"

    mission = state["active_mission"]
    points = score_answer(clean_answer, mission["keywords"])

    if points < 16:
        return (
            "Pergjigjja eshte pak e shkurter ose mungojne fjalet kryesore.\n"
            f"Provo perseri: {mission['task']}"
        )

    state["xp"] += mission["reward_xp"]
    state["coins"] += mission["reward_coins"]
    state["inventory"].append(mission["item"])
    state["completed_missions"].append(mission["id"])
    state["active_mission"] = None
    state["stats"]["missions_completed"] += 1

    messages = [
        f"Misioni u perfundua: {mission['title']}",
        f"+{mission['reward_xp']} XP",
        f"+{mission['reward_coins']} coins",
        f"Item i ri: {mission['item']}",
    ]
    messages.extend(level_up_if_needed())
    messages.extend(check_achievements())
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
        return "Nuk ka quiz aktiv. Shkruaj 'quiz'."

    clean_answer = answer.lower().strip()
    if clean_answer != question["answer"]:
        return f"Jo tamam. Hint: {question['hint']}"

    state["xp"] += 20
    state["coins"] += 5
    state["stats"]["quizzes_won"] += 1
    state["last_quiz"] = None

    messages = ["Sakte! +20 XP dhe +5 coins."]
    messages.extend(level_up_if_needed())
    messages.extend(check_achievements())
    save_game()
    return "\n".join(messages)


def statistics_tool():
    stats = state["stats"]

    return (
        "Statistikat:\n"
        f"- Komanda te ruajtura: {stats['commands']}\n"
        f"- Misione te perfunduara: {stats['missions_completed']}\n"
        f"- Quiz te fituara: {stats['quizzes_won']}\n"
        f"- Udhetime: {stats['travels']}\n"
        f"- Item-a ne inventar: {len(state['inventory'])}\n"
        f"- Badges: {len(state['badges'])}"
    )


def badges_tool():
    if not state["badges"]:
        return "Ende nuk ke badges."

    return "Badges:\n" + "\n".join(f"- {badge}" for badge in state["badges"])


def inventory_tool():
    return "Inventari:\n" + "\n".join(f"- {item}" for item in state["inventory"])


def shop_tool():
    lines = ["Dyqani:"]

    for name, item in SHOP_ITEMS.items():
        lines.append(f"- {name}: {item['price']} coins, {item['description']}")

    lines.append("Bli me: blej: kafe / blej: libri / blej: usb")
    return "\n".join(lines)


def buy_tool(item_name):
    clean_item = item_name.lower().strip()

    if clean_item not in SHOP_ITEMS:
        return "Ky item nuk ekziston ne dyqan. Shkruaj 'dyqan'."

    item = SHOP_ITEMS[clean_item]
    if state["coins"] < item["price"]:
        return f"Nuk ke mjaft coins per {clean_item}."

    state["coins"] -= item["price"]
    messages = [f"Bleve {clean_item}."]

    if item["kind"] == "energy":
        state["energy"] = min(100, state["energy"] + item["amount"])
        messages.append(f"Energji +{item['amount']}.")
    elif item["kind"] == "xp":
        state["xp"] += item["amount"]
        messages.append(f"XP +{item['amount']}.")
        messages.extend(level_up_if_needed())
    elif item["kind"] == "item":
        state["inventory"].append(item["item"])
        messages.append(f"Item i ri: {item['item']}.")

    messages.extend(check_achievements())
    save_game()
    return "\n".join(messages)


def rest_tool():
    state["energy"] = min(100, state["energy"] + 35)
    messages = ["Pushove ne kamp. Energji +35."]
    messages.extend(check_achievements())
    save_game()
    return "\n".join(messages)


def history_tool():
    if not history:
        return "Nuk ka ende histori."

    recent_items = history[-7:]
    lines = []

    for index, item in enumerate(recent_items, start=1):
        lines.append(f"{index}. [{item['timestamp']}] {item['input']} -> {item['intent']}")

    return "\n".join(lines)


def suggestion_tool(user_input):
    clean_input = user_input.lower().strip().split(" ", 1)[0]
    matches = get_close_matches(clean_input, COMMANDS, n=1, cutoff=0.55)

    if matches:
        return f"Nuk e kuptova komanden. A mos deshe '{matches[0]}'?"

    return "Nuk e kuptova komanden. Shkruaj 'help'."


def help_tool():
    return (
        "Komandat:\n"
        "- emri: Arianit\n"
        "- status\n"
        "- harta\n"
        "- shko: kulla\n"
        "- mision\n"
        "- pergjigje: algoritmi eshte liste hapash qe zgjidh nje problem\n"
        "- quiz\n"
        "- quiz: json\n"
        "- statistika\n"
        "- badges\n"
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
        response = build_response(intent, None, "Aventura u ruajt. Shihemi!")
    elif intent == "help":
        response = build_response(intent, None, help_tool())
    elif intent == "set_name":
        response = build_response(intent, "set_name_tool", set_name_tool(user_input.split(":", 1)[1]))
    elif intent == "status":
        response = build_response(intent, "status_tool", status_tool())
    elif intent == "map":
        response = build_response(intent, "map_tool", map_tool())
    elif intent == "travel":
        response = build_response(intent, "travel_tool", travel_tool(user_input.split(":", 1)[1]))
    elif intent == "new_mission":
        response = build_response(intent, "new_mission_tool", new_mission_tool())
    elif intent == "mission_answer":
        response = build_response(
            intent,
            "mission_answer_tool",
            mission_answer_tool(user_input.split(":", 1)[1]),
        )
    elif intent == "quiz":
        response = build_response(intent, "quiz_tool", quiz_tool())
    elif intent == "quiz_answer":
        response = build_response(intent, "quiz_answer_tool", quiz_answer_tool(user_input.split(":", 1)[1]))
    elif intent == "statistics":
        response = build_response(intent, "statistics_tool", statistics_tool())
    elif intent == "badges":
        response = build_response(intent, "badges_tool", badges_tool())
    elif intent == "inventory":
        response = build_response(intent, "inventory_tool", inventory_tool())
    elif intent == "shop":
        response = build_response(intent, "shop_tool", shop_tool())
    elif intent == "buy":
        response = build_response(intent, "buy_tool", buy_tool(user_input.split(":", 1)[1]))
    elif intent == "rest":
        response = build_response(intent, "rest_tool", rest_tool())
    elif intent == "history":
        response = build_response(intent, "history_tool", history_tool())
    else:
        response = build_response(intent, "suggestion_tool", suggestion_tool(user_input))

    add_history(user_input, response)
    return response


def print_response(response):
    print("\n=== Dita 22 - Detyra ===")
    print(f"Intent: {response['intent']}")
    print(f"Tool: {response['tool_used']}")
    print(f"Rezultati:\n{response['result']}")
    print("=" * 35)


def main():
    load_game()
    print("Dita 22 - Zgjidhja e detyres u nis.")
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


if __name__ == "__main__":
    main()
