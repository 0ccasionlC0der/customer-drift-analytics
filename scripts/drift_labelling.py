# scripts/drift_labeling.py
import pandas as pd

def label_drift(weekly_metrics: pd.DataFrame) -> pd.DataFrame:
    weekly_metrics = weekly_metrics.sort_values(['CustomerID', 'Week'])
    
    # Compute week-to-week % change in spend
    weekly_metrics['spend_pct_change'] = weekly_metrics.groupby('CustomerID')['spend'].pct_change().fillna(0)
    
    # Drift labeling function
    def drift_level(x):
        if abs(x) < 0.1:
            return 'Stable'
        elif abs(x) < 0.3:
            return 'Mild Drift'
        else:
            return 'High Drift'
    
    weekly_metrics['drift_label'] = weekly_metrics['spend_pct_change'].apply(drift_level)
    return weekly_metrics
