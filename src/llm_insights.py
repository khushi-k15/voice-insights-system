"""
llm_insights.py

Calls the Gemini API with a structured prompt to extract summary,
key issues, sentiment, and risk flag from a cleaned conversation.
"""

import os
import json
import re
import google.generativeai as genai


def _configure():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise EnvironmentError("GEMINI_API_KEY not set in environment.")
    genai.configure(api_key=api_key)


def load_prompt_template(filepath: str = "prompts/insights_prompt.txt") -> str:
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()


def format_conversation(turns: list[dict]) -> str:
    """Turns the cleaned turn list into readable text for the prompt."""
    return "\n".join(f'{t["speaker"]}: {t["text"]}' for t in turns)


def build_prompt(turns: list[dict], template_path: str = "prompts/insights_prompt.txt") -> str:
    template = load_prompt_template(template_path)
    conversation_text = format_conversation(turns)
    return template.replace("{{conversation}}", conversation_text)


def _extract_json(raw_text: str) -> dict:
    """Strips markdown code fences if present, then parses JSON."""
    cleaned = re.sub(r"^```(json)?|```$", "", raw_text.strip(), flags=re.MULTILINE).strip()
    return json.loads(cleaned)


def get_llm_insights(turns: list[dict], model_name: str = "gemini-2.5-flash") -> dict:
    """
    Sends the conversation to Gemini and returns parsed structured insights.
    Falls back to a safe default structure if parsing fails.
    """
    _configure()
    prompt = build_prompt(turns)
    model = genai.GenerativeModel(model_name)

    response = model.generate_content(prompt)
    raw_text = response.text

    try:
        return _extract_json(raw_text)
    except (json.JSONDecodeError, AttributeError) as e:
        print(f"[WARN] Failed to parse LLM JSON output: {e}")
        print(f"[WARN] Raw response was: {raw_text!r}")
        return {
            "summary": "Unable to generate summary.",
            "key_issues": [],
            "sentiment": "neutral",
            "risk_flag": {"value": "No", "reason": "LLM output could not be parsed."},
        }


if __name__ == "__main__":
    from preprocess import run_preprocessing

    turns = run_preprocessing("data/sample_conversation.json")
    result = get_llm_insights(turns)
    print(json.dumps(result, indent=2))