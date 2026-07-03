"""
main.py

Entry point for the Voice Insights System.
Usage: python main.py [path_to_input_json]
"""

import sys
from src.pipeline import run_pipeline, save_output


def main():
    input_path = sys.argv[1] if len(sys.argv) > 1 else "data/sample_conversation.json"
    result = run_pipeline(input_path)
    save_output(result)
    print("\nFinal Output:")
    import json
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()