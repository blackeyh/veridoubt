import pandas as pd
import numpy as np
from tqdm import tqdm


def main():
    rows = []

    for i in tqdm(range(5), desc="Creating test rows"):
        rows.append({
            "id": i,
            "question": f"Test question {i}",
            "score": np.random.random(),
        })

    df = pd.DataFrame(rows)
    print(df)


if __name__ == "__main__":
    main()
