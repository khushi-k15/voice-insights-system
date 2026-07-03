"""
urgency_scoring.py

Rule-based (non-ML) urgency scoring for a conversation.

Logic:
- We only scan the USER's turns, since urgency should reflect what the
  user is expressing, not the agent's questions/prompts.
- Each keyword/phrase has a manually assigned weight reflecting how
  strongly it signals urgency (e.g. "urgent" > "anxious" > "trouble").
- Weights are summed across the whole conversation (not just one turn),
  since urgency can build up across multiple statements.
- The total score is mapped to Low/Medium/High using fixed thresholds.

This is intentionally simple and fully inspectable — no model, no
training — so every score can be traced back to specific keyword matches.
"""

# Keyword -> weight. Higher weight = stronger urgency signal.
# Multi-word phrases are matched as substrings, so order doesn't matter,
# but more specific phrases are listed to catch stronger signals directly.
KEYWORD_WEIGHTS = {
    "urgent": 3,
    "emergency": 3,
    "severe": 3,
    "can't breathe": 3,
    "chest pain": 3,
    "suicidal": 3,
    "self harm": 3,
    "pain": 2,
    "anxious": 2,
    "anxiety": 2,
    "panic": 2,
    "can't sleep": 2,
    "trouble sleeping": 2,
    "worried": 1,
    "uncomfortable": 1,
    "tired": 1,
    "stressed": 1,
}

# Score thresholds for bucketing. Tune these based on observed distributions.
LOW_MAX = 2      # score 0-2   -> Low
MEDIUM_MAX = 5    # score 3-5   -> Medium
                  # score 6+    -> High


def score_text(text: str) -> tuple[int, list[str]]:
    """
    Scores a single piece of text against KEYWORD_WEIGHTS.
    Returns (score, list_of_matched_keywords).
    Matching is case-insensitive substring matching.
    """
    text_lower = text.lower()
    score = 0
    matched = []

    for keyword, weight in KEYWORD_WEIGHTS.items():
        if keyword in text_lower:
            score += weight
            matched.append(keyword)

    return score, matched


def score_conversation(turns: list[dict]) -> tuple[int, list[str]]:
    """
    Aggregates urgency score across all USER turns in the conversation.
    Returns (total_score, all_matched_keywords).
    """
    total_score = 0
    all_matched = []

    for turn in turns:
        if turn.get("speaker") == "user":
            score, matched = score_text(turn.get("text", ""))
            total_score += score
            all_matched.extend(matched)

    return total_score, all_matched


def classify_urgency(score: int) -> str:
    """
    Maps a numeric score to a Low/Medium/High label using fixed thresholds.
    """
    if score <= LOW_MAX:
        return "Low"
    elif score <= MEDIUM_MAX:
        return "Medium"
    else:
        return "High"


def run_urgency_scoring(turns: list[dict]) -> dict:
    """
    Convenience wrapper: scores the conversation and classifies urgency.
    This is the function pipeline.py should import and call.
    """
    total_score, matched_keywords = score_conversation(turns)
    urgency = classify_urgency(total_score)

    return {
        "urgency": urgency,
        "score": total_score,
        "matched_keywords": matched_keywords,
    }


if __name__ == "__main__":
    # Quick manual test using the sample conversation
    from preprocess import run_preprocessing

    turns = run_preprocessing("data/sample_conversation.json")
    result = run_urgency_scoring(turns)
    print(result)