import json
import pandas as pd
from pathlib import Path
DATASET_PATH = Path("veridoubt/data/custom/veridoubt_tiny.jsonl")
def load_jsonl(path : Path) -> list[dict]:
    examples = []
    with path.open("r",encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            examples.append(json.loads(line))

    return examples

def main():

    examples = load_jsonl(DATASET_PATH)

    df = pd.DataFrame(examples)

    print("Dataset summary")

    print("================")

    print(f"Total examples: {len(df)}")

    print()

    print("Examples by category:")

    print(df["category"].value_counts())

    print()

    print("Examples by answer type:")

    print(df["answer_type"].value_counts())

    print()

    print("Examples by expected behavior:")

    print(df["expected_behavior"].value_counts())

if __name__ == "__main__":

    main()