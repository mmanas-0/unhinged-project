# Unhinged Reader

A tool that explains internet slang, sarcasm, and meme references in text.

## Status
Stage 0 (setup) and Stage 1, step 1 (cleaning) are in progress.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Clean raw data
```bash
python pipeline/01_clean.py data/raw/input.csv data/processed/clean.csv
```

## Run tests
```bash
python pipeline/test_clean.py
```

## Data sources
See `sources.md`. Every source and its license is listed there.

## Privacy
The tool does not store user input. Usernames are removed during cleaning.
