# netsentinel

## Data cleaning (CIC-IDS2017)

Cleaning is done by `clean()` in `src/clean.py`.

| Step | Rows |
|---|---|
| Before cleaning | 2,830,743 |
| Dropped: NaN/inf (zero-duration flows) | 2,867 |
| Dropped: exact duplicates | 264,769 |
| **After cleaning** | **2,563,107** |

- Removed 8 constant columns and fixed 3 garbled Web Attack labels.
- SSH-Patator (45.4%) and PortScan (42.9%) lost the largest share of rows, because repetitive attacks create many identical flows.
- BENIGN traffic went from 80.3% to 83.4% of the data.