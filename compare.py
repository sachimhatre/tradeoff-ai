import json

def load_options():
    with open("data/options.json", "r") as f:
        return json.load(f)

def compare_options(request):
    all_options = load_options()
    response = []

    for option in request.options:
        data = all_options.get(option, {})
        response.append({
            "option": option,
            "pros": data.get("pros", []),
            "cons": data.get("cons", []),
            "best_for": data.get("best_for", "N/A"),
            "trade_off": data.get("trade_off", "N/A")
        })

    return {
        "constraints_considered": request.constraints,
        "comparison": response,
        "decision_guidance": "Choose the option that best aligns with your highest priority constraint."
    }
