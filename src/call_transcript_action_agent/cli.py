import argparse
import json
from pathlib import Path
from .core import analyze_transcript


def main() -> None:
    parser = argparse.ArgumentParser(description="Extract structured actions from a transcript.")
    parser.add_argument("transcript", type=Path)
    args = parser.parse_args()
    print(json.dumps(analyze_transcript(args.transcript.read_text(encoding="utf-8")), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
