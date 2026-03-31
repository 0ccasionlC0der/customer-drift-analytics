# scripts/analysis.py
import pandas as pd
from pathlib import Path

def load_dataset(file_path: str = "../data/online_retail_II.xlsx") -> pd.DataFrame:
    path = Path(__file__).parent / file_path
    if not path.exists():
        raise FileNotFoundError(f"Dataset not found at {path}. Please check the path.")
    
    df = pd.read_excel(path)
    print("Dataset loaded successfully!")
    return df



