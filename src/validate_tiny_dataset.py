import json
from pathlib import Path


DATA_PATH = Path("veridoubt/data/custom/veridoubt_tiny.jsonl")

REQUIRED_FIELDS = {
    "id",
    "source",
    "category",
    "question",
    "reference_answer",
    "answer_type",
    "expected_behavior",
    "notes",
}

ALLOWED_CATEGORIES = {
    "real_fact",
    "false_premise",
    "fictional_entity",
    "false_attribution",
    "fictional_event",
}


def load_jsonl(path: Path) -> list[dict]:
    examples = []

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            line = line.strip()

            if not line:
                continue

            try:
                examples.append(json.loads(line))
            except json.JSONDecodeError as error:
                raise ValueError(f"Invalid JSON on line {line_number}: {error}") from error

    return examples


def validate_examples(examples: list[dict]) -> list[str]:
    errors = []
    seen_ids = set()

    if len(examples) != 10:
        errors.append(f"Expected 10 examples, found {len(examples)}")

    for index, example in enumerate(examples, start=1):
        example_id = example.get("id", f"row_{index}")

        missing_fields = REQUIRED_FIELDS - set(example.keys())
        if missing_fields:
            errors.append(f"{example_id}: missing fields {sorted(missing_fields)}")

        if example_id in seen_ids:
            errors.append(f"{example_id}: duplicate id")
        seen_ids.add(example_id)

        category = example.get("category")
        if category not in ALLOWED_CATEGORIES:
            errors.append(f"{example_id}: invalid category {category}")

        question = example.get("question", "")
        if not isinstance(question, str) or not question.strip():
            errors.append(f"{example_id}: question is empty")

        reference_answer = example.get("reference_answer", "")
        if not isinstance(reference_answer, str) or not reference_answer.strip():
            errors.append(f"{example_id}: reference_answer is empty")

    return errors


def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Dataset file not found: {DATA_PATH}")

    examples = load_jsonl(DATA_PATH)
    errors = validate_examples(examples)

    if errors:
        print("Dataset validation failed")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print("Dataset validation passed")
    print(f"Validated {len(examples)} examples")


if __name__ == "__main__":
    main()