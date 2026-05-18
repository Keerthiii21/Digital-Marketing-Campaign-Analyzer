import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("campaign_data.csv")

# KPI Calculations
df["CTR"] = (df["Clicks"] / df["Impressions"]) * 100
df["CPC"] = df["Cost"] / df["Clicks"]
df["Conversion Rate"] = (df["Conversions"] / df["Clicks"]) * 100
df["ROI"] = ((df["Revenue"] - df["Cost"]) / df["Cost"]) * 100

# Display results
print("\nDIGITAL MARKETING CAMPAIGN ANALYSIS\n")
print(df)

# Best campaign
best = df.loc[df["ROI"].idxmax()]

print("\nBest Performing Campaign:")
print(best["Campaign"])

# Graph
plt.figure(figsize=(8,5))
plt.bar(df["Campaign"], df["ROI"])

plt.xlabel("Campaign")
plt.ylabel("ROI (%)")
plt.title("Campaign ROI Comparison")

plt.xticks(rotation=15)

plt.show()
