"""CSV and tabular data loading utilities."""

import pandas as pd


def load_dataframe(filepath: str) -> pd.DataFrame:
    """
    Load a CSV file into a pandas DataFrame.

    Args:
        filepath: Path to the CSV file.

    Returns:
        A pandas DataFrame with the CSV contents.
    """
    return pd.read_csv(filepath)
