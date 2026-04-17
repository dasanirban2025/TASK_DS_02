import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("Task02.csv")

print("Dataset shape:", df.shape)
print(df.head())

# Check missing values
print("\nMissing values per column:")
print(df.isnull().sum())

# Handle missing values
# TotalCharges column mein blanks ko numeric mein convert karo
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'] = df['TotalCharges'].fillna(df['TotalCharges'].median())

# MonthlyCharges agar missing ho toh median se fill
df['MonthlyCharges'] = df['MonthlyCharges'].fillna(df['MonthlyCharges'].median())

# Drop rows if customerID missing
df = df.dropna(subset=['customerID'])

# Convert data types
df['Churn'] = df['Churn'].astype('category')
df['gender'] = df['gender'].astype('category')
df['Contract'] = df['Contract'].astype('category')

# Remove duplicates
df = df.drop_duplicates(subset=['customerID'])

# Feature Engineering
# Tenure already given hai (months), use kar sakte ho
df['Revenue'] = df['tenure'] * df['MonthlyCharges']

# Save cleaned dataset
df.to_csv("Task02_cleaned.csv", index=False)

print("\n✅ Data cleaning complete. Cleaned dataset saved as 'Task02_cleaned.csv'")
