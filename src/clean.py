"""Cleaning steps for CIC-IDS2017, based on the Day 31 audit."""
import numpy as np
import pandas as pd

# The 8 columns that were always zero (from Day 31)
CONSTANT_COLS = [
    "Bwd PSH Flags", "Bwd URG Flags",
    "Fwd Avg Bytes/Bulk", "Fwd Avg Packets/Bulk", "Fwd Avg Bulk Rate",
    "Bwd Avg Bytes/Bulk", "Bwd Avg Packets/Bulk", "Bwd Avg Bulk Rate",
]


def clean(df, verbose=True):
    df = df.copy()
    start_rows = len(df)

    # Fix 1: remove hidden spaces from column names
    df.columns = df.columns.str.strip()

    # Fix 2: turn inf into NaN, then drop rows with NaN
    df = df.replace([np.inf, -np.inf], np.nan)
    before = len(df)
    df = df.dropna()
    dropped_bad = before - len(df)

    # Fix 3: drop duplicate rows
    before = len(df)
    df = df.drop_duplicates()
    dropped_dup = before - len(df)

    # Fix 4: drop the always-zero columns
    to_drop = [c for c in CONSTANT_COLS if c in df.columns]
    df = df.drop(columns=to_drop)

    # Renumber the rows 0, 1, 2, ...
    df = df.reset_index(drop=True)

    if verbose:
        print("Start rows:        ", start_rows)
        print("Dropped NaN/inf:   ", dropped_bad)
        print("Dropped duplicates:", dropped_dup)
        print("Dropped columns:   ", len(to_drop))
        print("Final shape:       ", df.shape)

    return df
