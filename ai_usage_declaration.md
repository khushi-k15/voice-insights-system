# AI Usage Declaration

Tool(s) used: Claude (Anthropic), used interactively during development.

Where used:
- Structuring the project (folder layout, module breakdown)
- Drafting initial versions of preprocess.py, urgency_scoring.py, llm_insights.py,
  pipeline.py, main.py, and audio_features.py
- Debugging the Gemini model-not-found error and prompt file corruption issue
- Drafting the LLM prompt in prompts/insights_prompt.txt

Sample prompts:
- "Explain the problem, required inputs/outputs, and folder structure for this task."
- "Give me preprocess.py, explain each function before the code."
- "I'm getting this error [pasted traceback] — explain why before fixing."

What I modified/implemented manually:
- Reviewed and tested every file by running it directly against the sample data
- Fixed the prompt file corruption issue by manually re-creating the file content
- Verified the Gemini model list for my API key and selected gemini-2.5-flash
- Adjusted urgency scoring keyword weights/thresholds after reviewing the logic