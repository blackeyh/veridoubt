import pandas as pd 
import json
from pathlib import Path
DATA_PATH = Path("veridoubt/data/custom/veridoubt_tiny.jsonl")

def data_loader(path: Path) -> list[dict]:
    examples = []
    with path.open("r",encoding="utf-8") as file:
        for line in file:
            examples.append(json.loads(line))
    return examples
        
def main():
    examples = data_loader(DATA_PATH)
    df = pd.DataFrame(examples)
    print(df[["id"]])

main()