import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("attendance.csv")
if df.empty:
    print("No attendance records to chart.")
else:
    # Convert to datetime
    df["Month"] = pd.to_datetime(df["Time"]).dt.to_period("M")
    monthly_counts = df.groupby("Month").size()
    monthly_counts.index = monthly_counts.index.astype(str)   # To make x-axis pretty
    plt.figure(figsize=(8,5))
    monthly_counts.plot(kind="bar", color="coral")
    plt.title("Total Attendance per Month")
    plt.xlabel("Month (YYYY-MM)")
    plt.ylabel("Attendance Count")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

