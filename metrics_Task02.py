import pandas as pd

# Load cleaned dataset
df = pd.read_csv("Task02_cleaned.csv")

# Churn Rate
churn_rate = df[df['Churn']=="Yes"].shape[0] / df.shape[0]
print("Churn Rate:", round(churn_rate*100, 2), "%")

# Retention Rate
retention_rate = df[df['Churn']=="No"].shape[0] / df.shape[0]
print("Retention Rate:", round(retention_rate*100, 2), "%")

# Average Customer Lifetime
avg_tenure = df['tenure'].mean()
print("Average Customer Lifetime (months):", round(avg_tenure, 2))

# Average Revenue per Customer
avg_revenue = df['Revenue'].mean()
print("Average Revenue per Customer:", round(avg_revenue, 2))
