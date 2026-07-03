# Voice Insights System

## Approach
A modular pipeline that takes a transcribed agent/user conversation and produces
structured insights: summary, key issues, sentiment, risk flag, and urgency.

1. `src/preprocess.py` — cleans and validates raw conversation JSON, dropping
   malformed turns (empty text, missing fields, unrecognized speaker labels).
2. `src/llm_insights.py` — sends the cleaned conversation to Gemini
   (gemini-2.5-flash) using a structured prompt (see `prompts/insights_prompt.txt`),
   requesting summary, key_issues, sentiment, and risk_flag as JSON.
3. `src/urgency_scoring.py` — independent, rule-based keyword scoring over the
   user's turns only, mapped to Low/Medium/High urgency. No ML training involved,
   fully deterministic and explainable.
4. `src/audio_features.py` — bonus pseudo-code showing how pitch/energy features
   (via librosa) could supplement the text-based urgency score.
5. `src/pipeline.py` / `main.py` — orchestrate the above and write final output
   to `output/result.json`.

## Assumptions
- Urgency scoring only considers user turns, not agent turns.
- Unrecognized speaker labels are kept (not silently dropped) but flagged.
- Empty/whitespace-only text turns are dropped as invalid.
- Risk flag "Yes" is reserved for clear serious/urgent signals, not mild discomfort.

## Improvements with more time
- Migrate from deprecated `google.generativeai` to `google.genai` SDK.
- Add automated tests for preprocessing edge cases.
- Combine LLM-based risk detection with the rule-based urgency score into a
  single weighted confidence score.
- Implement real audio feature extraction (librosa) if audio files were provided.
- Add retry/backoff logic around the Gemini API call for reliability.