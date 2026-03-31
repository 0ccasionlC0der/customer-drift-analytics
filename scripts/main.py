# scripts/main.py
from analysis import load_dataset
from data_preprocessing import preprocess_data
from aggregation import aggregate_weekly, save_weekly_metrics
from drift_labelling import label_drift

def run_pipeline():
    # Load dataset
    df = load_dataset("../data/online_retail_II.xlsx")
    
    # Preprocess
    df = preprocess_data(df)
    
    # Aggregate weekly metrics
    weekly_metrics = aggregate_weekly(df)
    
    # Apply drift labeling
    weekly_metrics = label_drift(weekly_metrics)
    
    # Save metrics
    save_weekly_metrics(weekly_metrics)
    
    # Sample output
    print("\nWeekly metrics sample:")
    print(weekly_metrics.head(10))

if __name__ == "__main__":
    run_pipeline()
