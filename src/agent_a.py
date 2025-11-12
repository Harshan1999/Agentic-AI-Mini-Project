from typing import List, Dict, Any
from .agent_b import execute_task
from .utils import simple_rule_summary, openai_summarize_weather

def parse_request_to_tasks(user_request: str) -> List[Dict[str, Any]]:
    """
    Very simple parsing rules:
    - If mention 'weather' and a city name follows (or 'in <city>'), produce a get_weather task.
    - Also accept 'summarize' or 'short summary' to indicate a summarization step.
    This is intentionally simple and rule-based for the assignment.
    """
    req = user_request.lower()
    tasks = []

    city = None
    if " in " in req:
        after_in = req.split(" in ", 1)[1]
        city = " ".join(after_in.split()[:3]).strip(".,?")
    else:
        for known in ["new york", "london", "paris", "tokyo", "berlin"]:
            if known in req:
                city = known
                break

    if "weather" in req:
        tasks.append({"type": "get_weather", "payload": {"city": city or "New York"}})

    summarize = any(p in req for p in ["summary", "summarize", "short summary", "brief summary"])

    return tasks, summarize

def orchestrate(user_request: str, use_openai: bool = False) -> Dict[str, Any]:
    tasks, summarize_flag = parse_request_to_tasks(user_request)
    responses = []
    errors = []

    for t in tasks:
        res = execute_task(t)
        if res.get("status") == "ok":
            responses.append(res)
        else:
            errors.append(res)

    final = {"original_request": user_request, "tasks": tasks, "responses": responses, "errors": errors}

    if responses:
        # assume first response contains weather
        weather = responses[0]["result"]
        # try OpenAI summarizer first if requested
        summary = None
        if use_openai:
            # create a readable text to send to LLM
            weather_text = str(weather)
            summary = openai_summarize_weather(weather_text)
        # fallback to rule-based summary
        if not summary:
            summary = simple_rule_summary(weather)

        final["final_summary"] = summary

    return final
