import pandas as pd
import matplotlib.pyplot as plt
import os

# ----------------------------
# Paths
# ----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
CSV_PATH = os.path.join(OUTPUT_DIR, "weekly_customer_metrics.csv")

# ----------------------------
# Load data
# ----------------------------
df = pd.read_csv(CSV_PATH)

print("Visualization data loaded:")
print(df.head())

# Ensure Week is datetime
df["Week"] = pd.to_datetime(df["Week"])

# ----------------------------
# Plot 1: Drift label distribution
# ----------------------------
plt.figure()
df["drift_label"].value_counts().plot(kind="bar")
plt.title("Customer Drift Distribution")
plt.xlabel("Drift Label")
plt.ylabel("Count")
plt.tight_layout()

plt.savefig(os.path.join(OUTPUT_DIR, "drift_distribution.png"))
plt.close()

# ----------------------------
# Plot 2: Spend trend for a sample customer
# ----------------------------
sample_customer = df["CustomerID"].iloc[0]
customer_df = df[df["CustomerID"] == sample_customer]

plt.figure()
plt.plot(customer_df["Week"], customer_df["spend"])
plt.title(f"Weekly Spend Trend – Customer {sample_customer}")
plt.xlabel("Week")
plt.ylabel("Spend")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(os.path.join(OUTPUT_DIR, "sample_customer_spend_trend.png"))
plt.close()

print("Visualizations saved to outputs/")


