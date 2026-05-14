def detect_intent(user_input):
    text = user_input.lower()

    if "llogarit" in text or "+" in text or "-" in text or "*" in text or "/" in text:
        return "math"

    if "lexo file" in text or "hap file" in text:
        return "file"

    return "general"


def calculator_tool(expression):
    try:
        return eval(expression)
    except Exception as error:
        return f"Gabim ne llogaritje: {error}"


def agent_response(user_input):
    intent = detect_intent(user_input)

    if intent == "math":
        expression = (
            user_input.lower()
            .replace("llogarit", "")
            .strip()
        )
        result = calculator_tool(expression)
        return {
            "intent": intent,
            "tool_used": "calculator_tool",
            "result": result,
        }

    if intent == "file":
        return {
            "intent": intent,
            "tool_used": "file_reader",
            "result": "Ketu me vone mund te shtosh logjiken per lexim te file-it.",
        }

    return {
        "intent": intent,
        "tool_used": None,
        "result": "Kjo kerkese mund te trajtohet me pergjigje normale.",
    }


examples = [
    "Llogarit 25 * 16",
    "Lexo file notes.txt",
    "Cfare eshte nje AI Agent?",
]

for item in examples:
    print(f"Input: {item}")
    print(agent_response(item))
    print("-" * 40)

