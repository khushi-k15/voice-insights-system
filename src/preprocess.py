import json
import os


VALID_SPEAKERS = {"agent", "user"}


def load_conversation(filepath: str) -> dict:
    """
    Loads and parses the input JSON file.
    Raises FileNotFoundError or ValueError with a clear message on failure.
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Input file not found: {filepath}")

    with open(filepath, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON in {filepath}: {e}")

    if not isinstance(data, dict) or "conversation" not in data:
        raise ValueError(
            "Input JSON must be an object with a 'conversation' key."
        )

    if not isinstance(data["conversation"], list):
        raise ValueError("'conversation' must be a list of turns.")

    return data


def clean_turn(turn: dict) -> dict | None:
    """
    Validates and cleans a single conversation turn.
    Returns a cleaned {"speaker": ..., "text": ...} dict, or None if the
    turn should be dropped (e.g. empty text after stripping).
    """
    if not isinstance(turn, dict):
        print(f"[WARN] Skipping non-dict turn: {turn!r}")
        return None

    speaker_raw = turn.get("speaker")
    text_raw = turn.get("text")

    if speaker_raw is None or text_raw is None:
        print(f"[WARN] Skipping turn missing speaker/text: {turn!r}")
        return None

    speaker = str(speaker_raw).strip().lower()
    text = str(text_raw).strip()

    # Edge case: empty or whitespace-only text
    if not text:
        print(f"[WARN] Skipping turn with empty text (speaker={speaker!r})")
        return None

    # Edge case: unrecognized speaker label — keep the turn but flag it,
    # rather than silently dropping potentially useful conversation content.
    if speaker not in VALID_SPEAKERS:
        print(f"[WARN] Unrecognized speaker label {speaker!r}, keeping as-is")

    return {"speaker": speaker, "text": text}


def preprocess_conversation(raw_data: dict) -> list[dict]:
    """
    Applies clean_turn to every turn in the raw conversation data,
    dropping invalid turns and returning the cleaned list.
    """
    cleaned = []
    for turn in raw_data.get("conversation", []):
        cleaned_turn = clean_turn(turn)
        if cleaned_turn is not None:
            cleaned.append(cleaned_turn)

    if not cleaned:
        print("[WARN] No valid turns remained after preprocessing.")

    return cleaned


def run_preprocessing(filepath: str) -> list[dict]:
    """
    Convenience wrapper: load + clean in one call.
    This is the function pipeline.py should import and call.
    """
    raw_data = load_conversation(filepath)
    return preprocess_conversation(raw_data)


if __name__ == "__main__":
    # Quick manual test when running this file directly
    result = run_preprocessing("data/sample_conversation.json")
    for turn in result:
        print(turn)