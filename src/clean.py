"""Cleaning steps for CIC-IDS2017, based on the Day 31 data-quality audit."""
import numpy as np
import pandas as pd

# Columns that were all zero across the full dataset (Day 31 audit)
CONSTANT_COLS = [
    "Bwd PSH Flags", "Bwd URG Flags",
    "Fwd Avg Bytes/Bulk", "Fwd Avg Packets/Bulk", "Fwd Avg Bulk Rate",
    "Bwd Avg Bytes/Bulk", "Bwd Avg Packets/Bulk", "Bwd Avg Bulk Rate",
]


def fix_labels(labels: pd.Series) -> pd.Series:
    """Replace the garbled dash in the three Web Attack labels."""
    return labels.astype(str).str.strip().str.replace(
        r"^Web Attack.*?(Brute Force|XSS|Sql Injection)$",
        r"Web Attack - \1",
        regex=True,
    )


def clean(df: pd.DataFrame, verbose: bool = True) -> pd.DataFrame:
    """Return a cleaned copy of a CIC-IDS2017 table."""
    df = df.copy()
    start_rows = len(df)

    # 1. Remove hidden spaces from column names
    df.columns = df.columns.str.strip()

    # 2. Turn inf into NaN, then drop every row with a NaN
    df = df.replace([np.inf, -np.inf], np.nan)
    before = len(df)
    df = df.dropna()
    dropped_bad = before - len(df)

    # 3. Drop exact duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    dropped_dup = before - len(df)

    # 4. Drop the constant columns (only the ones that exist)
    to_drop = [c for c in CONSTANT_COLS if c in df.columns]
    df = df.drop(columns=to_drop)

    # 5. Fix garbled Web Attack labels (new on Day 33)
    if "Label" in df.columns:
        df["Label"] = fix_labels(df["Label"])

    # 6. Renumber rows 0, 1, 2, ...
    df = df.reset_index(drop=True)

    if verbose:
        print(f"Start rows:             {start_rows:,}")
        print(f"Dropped NaN/inf rows:   {dropped_bad:,}")
        print(f"Dropped duplicate rows: {dropped_dup:,}")
        print(f"Dropped columns:        {len(to_drop)}")
        print(f"Final shape:            {df.shape}")

    return df