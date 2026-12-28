"""
Stage 1, step 1: clean raw text records.

What this does:
1. Reads a CSV file of raw records (one row per story or comment).
2. Removes empty rows, duplicates, and deleted/removed posts.
3. Removes usernames (anything like u/name or @name).
4. Writes a cleaned CSV to data/processed/.

Usage:
    python pipeline/01_clean.py data/raw/input.csv data/processed/clean.csv
"""

import re
import sys
from pathlib import Path

import pandas as pd

# Values Reddit uses when a post or comment was removed or deleted
REMOVED_MARKERS = {"[deleted]", "[removed]", "deleted", "removed", ""}

# Matches "u/username" and "@username" style mentions
USERNAME_PATTERN = re.compile(r"(?:u/|/u/|@)[A-Za-z0-9_-]+")


def strip_usernames(text: str) -> str:
    """Replace usernames with a neutral placeholder."""
    return USERNAME_PATTERN.sub("[user]", text)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Return a cleaned copy of the dataframe."""
    if "text" not in df.columns:
        raise ValueError("Input CSV must have a 'text' column.")

    df = df.copy()

    # Work on text as strings and trim spaces
    df["text"] = df["text"].fillna("").astype(str).str.strip()

    # Drop removed or empty content
    df = df[~df["text"].str.lower().isin(REMOVED_MARKERS)]

    # Remove usernames
    df["text"] = df["text"].apply(strip_usernames)

    # Drop exact duplicates, then rows that became empty
    df = df.drop_duplicates(subset=["text"])
    df = df[df["text"].str.len() > 0]

    # Give each row a stable id
    df = df.reset_index(drop=True)
    df.insert(0, "id", [f"rec_{i:06d}" for i in range(len(df))])

    return df


def main() -> None:
    if len(sys.argv) != 3:
        print("Usage: python pipeline/01_clean.py <input.csv> <output.csv>")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])

    raw = pd.read_csv(input_path)
    before = len(raw)

    cleaned = clean(raw)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cleaned.to_csv(output_path, index=False)

    print(f"Rows in:  {before}")
    print(f"Rows out: {len(cleaned)}")
    print(f"Saved to: {output_path}")


if __name__ == "__main__":
    main()
