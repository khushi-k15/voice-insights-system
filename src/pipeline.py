"""
pipeline.py

Orchestrates the full pipeline: preprocess -> LLM insights -> urgency
scoring -> combined final output matching the required schema.
"""

import json
from src.preprocess import run_preprocessing
from src.llm_insights import get_llm_insights
from src.urgency_scoring import run_urgency_scoring


def run_pipeline(input_filepath: str) -> dict:
    turns = run_preprocessing(input_filepath)

    if not turns:
        raise ValueError("No valid conversation turns to process.")

    llm_result = get_llm_insights(turns)
    urgency_result = run_urgency_scoring(turns)

    final_output = {
        "summary": llm_result.get("summary", ""),
        "key_issues": llm_result.get("key_issues", []),
        "sentiment": llm_result.get("sentiment", "neutral"),
        "risk_flag": llm_result.get(
            "risk_flag", {"value": "No", "reason": "Not determined."}
        ),
        "urgency": urgency_result["urgency"],
    }
    return final_output


def save_output(result: dict, output_path: str = "output/result.json"):
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2)
    print(f"Saved output to {output_path}")


if __name__ == "__main__":
    result = run_pipeline("data/sample_conversation.json")
    print(json.dumps(result, indent=2))
    save_output(result)