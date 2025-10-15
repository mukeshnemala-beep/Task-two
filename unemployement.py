# 📊 Unemployment Analysis with Python

# 1️⃣ Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2️⃣ Load Dataset
df = pd.read_csv("Unemployment in India (1).csv")
print("✅ Dataset Loaded Successfully!\n")
print(df.head())

# 3️⃣ Basic Info
print("\n📘 Dataset Information:")
print(df.info())

print("\n🧮 Missing Values:")
print(df.isnull().sum())

# 4️⃣ Data Cleaning
# Renaming columns for easier access
df.columns = ['Region', 'Date', 'Frequency', 'Estimated Unemployment Rate(%)',
              'Estimated Employed', 'Estimated Labour Participation Rate(%)', 'Area']

# Convert Date column to datetime
df['Date'] = pd.to_datetime(df['Date'])

# 5️⃣ Data Overview
print("\n📊 Summary Statistics:")
print(df.describe())

# 6️⃣ Unemployment Rate by Region
plt.figure(figsize=(12,6))
sns.barplot(x='Region', y='Estimated Unemployment Rate(%)', data=df)
plt.xticks(rotation=90)
plt.title("Unemployment Rate by Region in India")
plt.tight_layout()
plt.savefig("unemployment_rate_by_region.png", dpi=300)
plt.show()

# 7️⃣ Unemployment Trend Over Time
plt.figure(figsize=(10,5))
sns.lineplot(x='Date', y='Estimated Unemployment Rate(%)', data=df)
plt.title("Unemployment Rate Over Time in India")
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.savefig("unemployment_trend.png", dpi=300)
plt.show()

# 8️⃣ Compare Rural vs Urban Areas
plt.figure(figsize=(8,5))
sns.boxplot(x='Area', y='Estimated Unemployment Rate(%)', data=df, palette='Set2')
plt.title("Unemployment Rate: Rural vs Urban")
plt.savefig("rural_vs_urban.png", dpi=300)
plt.show()

# 9️⃣ Heatmap for Correlation
plt.figure(figsize=(6,4))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap='coolwarm')
plt.title("Correlation Heatmap")
plt.savefig("heatmap.png", dpi=300)
plt.show()

print("\n✅ Analysis Completed Successfully! Images saved as:")
print("  - unemployment_rate_by_region.png")
print("  - unemployment_trend.png")
print("  - rural_vs_urban.png")
print("  - heatmap.png")
