# data_preprocessing.py
import pandas as pd

def preprocess_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Preprocess the dataset:
    - Drop rows with missing Customer ID
    - Convert Customer ID to int
    - Convert InvoiceDate to datetime
    - Create Week column
    - Compute TotalPrice
    """
    # Drop rows with missing Customer ID and make a copy
    df = df.dropna(subset=['Customer ID']).copy()
    
    # Convert Customer ID to integer
    df['CustomerID'] = df['Customer ID'].astype(int)
    
    # Convert InvoiceDate to datetime
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    
    # Create Week column (week start date)
    df['Week'] = df['InvoiceDate'].dt.to_period('W').apply(lambda r: r.start_time)
    
    # Compute total price per transaction
    df['TotalPrice'] = df['Quantity'] * df['Price']
    
    return df

