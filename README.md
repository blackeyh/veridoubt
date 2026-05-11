# Veridoubt

Veridoubt is a benchmark for evaluating hallucination and verbalized uncertainty in open-weight large language models.

Most LLM benchmarks measure whether a model is right or wrong. Veridoubt also measures whether the model is appropriately uncertain when it does not know the answer.

The project evaluates models on:
- factual correctness
- hallucination rate
- verbalized confidence
- calibration
- abstention behavior

It also compares mitigation methods such as retrieval-augmented generation and fine-tuning for calibrated abstention.

## Project structure

```text
data/          Datasets and custom prompts
src/           Main Python code
experiments/   Experiment configuration files
results/       Model outputs and evaluation results
app/           Leaderboard web app
reports/       Technical report and figures
notebooks/     Exploratory notebooks
```

## Status

Phase 1: project setup.
