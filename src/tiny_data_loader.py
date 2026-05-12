import pandas as pd
from pathlib import Path
import json
DATA_PATH = Path("veridoubt/data/custom/veridoubt_tiny.jsonl")

def load_jsonl(path: Path) -> list[dict]:
    examples = []
    with path.open("r", encoding="utf-8") as file:
        for line in file:
            examples.append(json.loads(line))
    return examples
def main():
    examples = load_jsonl(DATA_PATH)
    df = pd.dataframe(examples)

main()