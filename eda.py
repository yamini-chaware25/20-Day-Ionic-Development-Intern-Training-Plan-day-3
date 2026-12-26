import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("dataset/students.csv")

# Display data
print("First 5 rows:")
print(df.head())

# Dataset information
print("\nDataset Information:")
print(df.info())

# Summary statistics
print("\nSummary Statistics:")
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Class counts
print("\nResult Counts:")
print(df["Result"].value_counts())

# Histogram
df["Marks"].hist()
plt.title("Marks Distribution")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.savefig("reports/histogram.png")
plt.show()

# Bar chart
df["Result"].value_counts().plot(kind="bar")
plt.title("Student Results")
plt.xlabel("Result")
plt.ylabel("Count")
plt.savefig("reports/class_counts.png")
plt.show()

# Scatter plot
plt.scatter(df["Study_Hours"], df["Marks"])
plt.title("Study Hours vs Marks")
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.savefig("reports/scatter_plot.png")
plt.show()

# Box plot
sns.boxplot(x=df["Marks"])
plt.title("Marks Box Plot")
plt.savefig("reports/box_plot.png")
plt.show()