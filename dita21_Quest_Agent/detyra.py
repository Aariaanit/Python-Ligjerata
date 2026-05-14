import json
import random
from datetime import datetime
from pathlib import Path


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
    {
        "id": "debug_challenge",
        "title": "Sfida e Debug-ut",
        "topic": "Debugging",
        "task": "Shpjego si e gjen nje gabim ne kod.",
        "reward_xp": 50,
        "reward_coins": 15,
        "item": "debug_lens",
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

    if text == "statistika":
        return "statistics"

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


def statistics_tool():
    return (
        f"Misione te perfunduara: {len(state['completed_missions'])}\n"
        f"Item-a ne inventar: {len(state['inventory'])}\n"
        f"Komanda ne histori: {len(history)}"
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
        "- usb: 20 coins, shton usb_drive ne inventar\n"
        "Bli me: blej: kafe, blej: libri ose blej: usb"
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

    if clean_item == "usb":
        if state["coins"] < 20:
            return "Nuk ke mjaft coins per usb."
        state["coins"] -= 20
        state["inventory"].append("usb_drive")
        save_game()
        return "Bleve usb. Item i ri: usb_drive."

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
        "- statistika\n"
        "- mision\n"
        "- pergjigje: funksioni merr input dhe kthen rezultat\n"
        "- quiz\n"
        "- quiz: json\n"
        "- inventar\n"
        "- dyqan\n"
        "- blej: kafe\n"
        "- blej: usb\n"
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
    elif intent == "statistics":
        response = build_response(intent, "statistics_tool", statistics_tool())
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


def main():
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


if __name__ == "__main__":
    main()
