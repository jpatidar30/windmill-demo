# summary: Data processor with pandas
# description: Process and analyze data using pandas

import pandas as pd
from typing import Dict, List

def create_dataframe(data: Dict[str, List]) -> pd.DataFrame:
    """Create a pandas DataFrame from dictionary"""
    return pd.DataFrame(data)

def get_summary_stats(data: Dict[str, List]) -> Dict:
    """Get summary statistics from data"""
    df = pd.DataFrame(data)
    return df.describe().to_dict()

def filter_data(data: Dict[str, List], column: str, threshold: float) -> Dict:
    """Filter dataframe based on threshold"""
    df = pd.DataFrame(data)
    filtered = df[df[column] > threshold]
    return filtered.to_dict(orient='list')
