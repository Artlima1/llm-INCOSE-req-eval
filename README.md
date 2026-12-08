# llm-INCOSE-req-eval

Evaluates whether natural-language requirements comply with the INCOSE
guidelines for writing requirements, using a LangGraph graph with one node
per rule.

## Setup

```bash
conda create -n incose-eval python=3.12 -y
conda activate incose-eval
pip install -r requirements.txt
cp .env.example .env   # then fill in your API key / LLM_MODEL
```

The model is chosen with `LLM_MODEL` using LangChain's `provider:model` format
(default `anthropic:claude-opus-5-5`). For other providers, install the matching
`langchain-<provider>` package.

## Run

```bash
cd src
python -m incose_eval "The system shall log every failed login attempt."
```

## Evaluate on the dataset

Runs the graph on every requirement in `data/requirements_INCOSE_violations.csv`
(TRUE = rule violated), compares the verdicts with the labels, and writes
`predictions.csv`, `metrics.json` and `report.md` to `results/<timestamp>_<model>/`.
Only rules that are both implemented in `rules.py` and labelled in the dataset are evaluated.

```bash
cd src
python -m incose_eval.evaluate            # whole dataset
python -m incose_eval.evaluate --limit 1  # quick smoke test
```
