# scripts/aggregation.py
import pandas as pd
from pathlib import Path

def aggregate_weekly(df: pd.DataFrame) -> pd.DataFrame:
    weekly_metrics = df.groupby(['CustomerID', 'Week']).agg(
        sessions=('Invoice', 'nunique'),           # number of invoices
        purchases=('Quantity', 'sum'),             # total items bought
        spend=('TotalPrice', 'sum'),               # total money spent
        active_days=('InvoiceDate', lambda x: x.dt.date.nunique())  # unique days active
    ).reset_index()
    
    # Average order value
    weekly_metrics['avg_order_value'] = weekly_metrics['spend'] / weekly_metrics['sessions']
    
    return weekly_metrics

def save_weekly_metrics(weekly_metrics: pd.DataFrame, output_path: str = "../outputs/weekly_customer_metrics.csv"):
    path = Path(__file__).parent / output_path
    path.parent.mkdir(exist_ok=True, parents=True)
    weekly_metrics.to_csv(path, index=False)
    print(f"Weekly metrics saved to {path}")
