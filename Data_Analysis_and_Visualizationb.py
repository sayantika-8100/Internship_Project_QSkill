import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("student_data.csv")

# Display data
print("First 5 Rows:")
print(df.head())

# Dataset info
print("\nDataset Information:")
print(df.info())

# Statistical summary
print("\nSummary Statistics:")
print(df.describe())

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Average Marks
average_marks = df["Marks"].mean()
print("\nAverage Marks:", average_marks)

# Bar Chart
dept_avg = df.groupby("Department")["Marks"].mean()

plt.figure(figsize=(8,5))
dept_avg.plot(kind='bar')
plt.title("Average Marks by Department")
plt.xlabel("Department")
plt.ylabel("Average Marks")
plt.show()

# Scatter Plot
plt.figure(figsize=(8,5))
plt.scatter(df["Attendance"], df["Marks"])
plt.title("Attendance vs Marks")
plt.xlabel("Attendance (%)")
plt.ylabel("Marks")
plt.show()

# Heatmap
plt.figure(figsize=(8,6))
sns.heatmap(df.corr(numeric_only=True), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()