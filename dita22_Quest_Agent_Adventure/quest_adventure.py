import json
import random
from datetime import date, datetime
from difflib import get_close_matches
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
SAVE_FILE = BASE_DIR / "adventure_save.json"
HISTORY_FILE = BASE_DIR / "adventure_history.json"


LOCATIONS = {
    "kampi": {
        "title": "Kampi i Koduesit",
        "description": "Vendi ku pushon, sheh statusin dhe planifikon hapin tjeter.",
        "energy_cost": 0,
    },
    "pylli": {
        "title": "Pylli i Loop-ave",
        "description": "Ketu sterviten for loops, while loops dhe mendimi me hapa.",
        "energy_cost": 8,
    },
    "arkiva": {
        "title": "Arkiva JSON",
        "description": "Dhome me file, save data dhe kujtime te ruajtura.",
        "energy_cost": 10,
    },
    "laboratori": {
        "title": "Laboratori i Agentit",
        "description": "Ketu testohen intent-et, tools dhe workflow-et.",
        "energy_cost": 12,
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
        "id": "debug_signal",
        "title": "Sinjali i Debug-ut",
        "location": "laboratori",
        "topic": "Debugging",
        "task": "Pershkruaj si e gjen nje gabim ne kod.",
        "keywords": ["gabim", "print", "test", "debug", "rresht"],
        "reward_xp": 70,
        "reward_coins": 25,
        "item": "debug_lens",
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
        "hint": "E perdor edhe ky projekt per save.",
    },
    {
        "question": "Si quhet qellimi i kuptuar nga input-i?",
        "answer": "intent",
        "hint": "detect_intent e kthen kete.",
    },
    {
        "question": "Cili loop punon derisa nje kusht eshte True?",
        "answer": "while",
        "hint": "E ke ne dita5.",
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
    "harta": {
        "price": 18,
        "description": "shton map_scroll ne inventar",
        "kind": "item",
        "item": "map_scroll",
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
    "daily",
    "daily:",
    "quiz",
    "quiz:",
    "stervitje",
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
        "daily_quest": None,
        "daily_date": "",
        "daily_completed_dates": [],
        "stats": {
            "commands": 0,
            "missions_completed": 0,
            "quizzes_won": 0,
            "travels": 0,
            "training_sessions": 0,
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
    state.update(load_json_file(SAVE_FILE, create_default_state()))
    state.setdefault("stats", create_default_state()["stats"])
    for key, value in create_default_state()["stats"].items():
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
    if text in {"daily", "ditor", "quest ditor"}:
        return "daily"
    if text.startswith("daily:"):
        return "daily_answer"
    if text in {"quiz", "pyetje"}:
        return "quiz"
    if text.startswith("quiz:"):
        return "quiz_answer"
    if text in {"stervitje", "train", "trajnim"}:
        return "training"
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

    if state["level"] >= 3:
        badge_message = add_badge("level_3_hero")
        if badge_message:
            messages.append(badge_message)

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

    if state["stats"]["quizzes_won"] >= 3:
        badge_message = add_badge("quiz_mind")
        if badge_message:
            messages.append(badge_message)

    if state["stats"]["travels"] >= 4:
        badge_message = add_badge("map_walker")
        if badge_message:
            messages.append(badge_message)

    return messages


def set_name_tool(name):
    clean_name = name.strip()

    if not clean_name:
        return "Shkruaj emrin pas ':'"

    state["player_name"] = clean_name
    save_game()
    return f"Mire se erdhe, {clean_name}. Kampi eshte gati per aventuren e dites 22."


def current_location():
    return LOCATIONS.get(state["location"], LOCATIONS["kampi"])


def status_tool():
    name = state["player_name"] or "pa emer"
    mission = state["active_mission"]["title"] if state["active_mission"] else "asnje"
    location = current_location()["title"]

    return (
        f"Lojtari: {name}\n"
        f"Lokacioni: {location}\n"
        f"Level: {state['level']}\n"
        f"XP: {state['xp']}/{state['level'] * 100}\n"
        f"Energji: {state['energy']}\n"
        f"Coins: {state['coins']}\n"
        f"Mision aktiv: {mission}\n"
        f"Badges: {len(state['badges'])}"
    )


def map_tool():
    lines = ["Harta e aventures:"]

    for key, location in LOCATIONS.items():
        marker = "*" if key == state["location"] else "-"
        lines.append(
            f"{marker} {key}: {location['title']} "
            f"(energji per udhetim: {location['energy_cost']})"
        )

    lines.append("Udheto me: shko: pylli / shko: arkiva / shko: laboratori")
    return "\n".join(lines)


def travel_tool(destination):
    clean_destination = destination.lower().strip()

    if clean_destination not in LOCATIONS:
        return "Ky lokacion nuk ekziston. Shkruaj 'harta' per lokacionet."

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
        if mission["id"] not in state["completed_missions"]
        and mission["location"] == state["location"]
    ]

    if not available_missions:
        return (
            "Nuk ka mision te ri ne kete lokacion.\n"
            "Shkruaj 'harta' dhe leviz ne nje vend tjeter."
        )

    if state["energy"] < 10:
        return "Je shume i lodhur per mision. Shkruaj 'pushim'."

    mission = random.choice(available_missions)
    state["active_mission"] = mission
    state["energy"] -= 10
    save_game()

    return (
        f"Mision i ri: {mission['title']}\n"
        f"Tema: {mission['topic']}\n"
        f"Detyra: {mission['task']}\n"
        "Kur te jesh gati shkruaj: pergjigje: ..."
    )


def score_answer(answer, keywords):
    clean_answer = answer.lower()
    words = clean_answer.split()
    points = len(words)

    for keyword in keywords:
        if keyword in clean_answer:
            points += 6

    return points


def complete_mission(mission, source):
    state["xp"] += mission["reward_xp"]
    state["coins"] += mission["reward_coins"]
    state["inventory"].append(mission["item"])

    if source == "normal":
        state["completed_missions"].append(mission["id"])
        state["active_mission"] = None
        state["stats"]["missions_completed"] += 1
    else:
        state["daily_completed_dates"].append(state["daily_date"])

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


def mission_answer_tool(answer):
    if not state["active_mission"]:
        return "Nuk ke mision aktiv. Shkruaj 'mision' per te nisur nje."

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

    return complete_mission(mission, "normal")


def choose_daily_quest():
    today = date.today().isoformat()

    if state["daily_date"] == today and state["daily_quest"]:
        return state["daily_quest"]

    mission = random.choice(MISSIONS).copy()
    mission["id"] = f"daily_{today}_{mission['id']}"
    mission["title"] = f"Daily Quest: {mission['title']}"
    mission["reward_xp"] += 15
    mission["reward_coins"] += 5
    mission["item"] = "daily_star"

    state["daily_date"] = today
    state["daily_quest"] = mission
    save_game()
    return mission


def daily_tool():
    quest = choose_daily_quest()

    if state["daily_date"] in state["daily_completed_dates"]:
        return "Daily quest per sot eshte perfunduar. Kthehu neser per nje tjeter."

    return (
        f"{quest['title']}\n"
        f"Tema: {quest['topic']}\n"
        f"Detyra: {quest['task']}\n"
        "Pergjigju me: daily: ..."
    )


def daily_answer_tool(answer):
    quest = choose_daily_quest()

    if state["daily_date"] in state["daily_completed_dates"]:
        return "E ke perfunduar daily quest per sot."

    clean_answer = answer.strip()
    if not clean_answer:
        return "Shkruaj pergjigjen pas 'daily:'"

    points = score_answer(clean_answer, quest["keywords"])
    if points < 16:
        return "Daily quest kerkon pak me shume shpjegim. Provo perseri."

    return complete_mission(quest, "daily")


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
        state["stats"]["quizzes_won"] += 1
        state.pop("last_quiz", None)
        messages = ["Sakte! +20 XP dhe +5 coins."]
        messages.extend(level_up_if_needed())
        messages.extend(check_achievements())
        save_game()
        return "\n".join(messages)

    return f"Jo tamam. Hint: {question['hint']}"


def training_tool():
    if state["energy"] < 15:
        return "Nuk ke mjaft energji per stervitje. Shkruaj 'pushim'."

    gain = random.randint(12, 25)
    state["energy"] -= 15
    state["xp"] += gain
    state["stats"]["training_sessions"] += 1

    messages = [f"Stervitje e kryer. +{gain} XP, -15 energji."]
    messages.extend(level_up_if_needed())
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
        f"- Stervitje: {stats['training_sessions']}\n"
        f"- Item-a ne inventar: {len(state['inventory'])}\n"
        f"- Badges: {len(state['badges'])}"
    )


def badges_tool():
    if not state["badges"]:
        return "Ende nuk ke badges. Kryej misione, quiz dhe udhetime per t'i fituar."

    return "Badges:\n" + "\n".join(f"- {badge}" for badge in state["badges"])


def inventory_tool():
    if not state["inventory"]:
        return "Inventari eshte bosh."

    return "Inventari:\n" + "\n".join(f"- {item}" for item in state["inventory"])


def shop_tool():
    lines = ["Dyqani:"]

    for name, item in SHOP_ITEMS.items():
        lines.append(f"- {name}: {item['price']} coins, {item['description']}")

    lines.append("Bli me: blej: kafe / blej: usb / blej: harta")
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
    save_game()
    return "Pushove ne kamp. Energji +35."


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

    return "Nuk e kuptova komanden. Shkruaj 'help' per listen."


def help_tool():
    return (
        "Komandat:\n"
        "- emri: Arianit\n"
        "- status\n"
        "- harta\n"
        "- shko: pylli\n"
        "- mision\n"
        "- pergjigje: for loop perserit mbi liste, while punon me kusht\n"
        "- daily\n"
        "- daily: json ruan te dhena ne file dhe mund te lexohet prape\n"
        "- quiz\n"
        "- quiz: json\n"
        "- stervitje\n"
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
        response = build_response(intent, None, "Aventura u ruajt. Shihemi ne misionin tjeter!")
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
    elif intent == "daily":
        response = build_response(intent, "daily_tool", daily_tool())
    elif intent == "daily_answer":
        response = build_response(
            intent,
            "daily_answer_tool",
            daily_answer_tool(user_input.split(":", 1)[1]),
        )
    elif intent == "quiz":
        response = build_response(intent, "quiz_tool", quiz_tool())
    elif intent == "quiz_answer":
        response = build_response(intent, "quiz_answer_tool", quiz_answer_tool(user_input.split(":", 1)[1]))
    elif intent == "training":
        response = build_response(intent, "training_tool", training_tool())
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
    print("\n=== Quest Adventure ===")
    print(f"Intent: {response['intent']}")
    print(f"Tool: {response['tool_used']}")
    print(f"Rezultati:\n{response['result']}")
    print("=" * 35)


def main():
    load_game()
    print("Dita 22 - Quest Agent Adventure u nis.")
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
