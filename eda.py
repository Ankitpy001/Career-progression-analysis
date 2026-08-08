import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("outputs", exist_ok=True)
df = pd.read_csv("data/raw_hr_data.csv")
print(df.shape)
df.head()

print(df.info())
print(df.describe())
print(df.columns.tolist())
print(df.isnull().sum())
print("Duplicate rows:", df.duplicated().sum())
print(df["Attrition"].value_counts())

#Visualization of age distribution of employees
plt.figure(figsize=(7,4))
sns.histplot(df['Age'], bins=20, kde=True, color="steelblue")
plt.title("Age Distribution Of Employees")
plt.xlabel("Age")
plt.savefig("outputs/age_distribution.png")
plt.show()

#Checking if promtion gap has any relation wioth attrition
plt.figure(figsize=(7,4))
sns.boxenplot(x="Attrition", y="YearsSinceLastPromotion", data=df, palette="Set2")
plt.title("Promotion Gap VS Attrition")
plt.xlabel("Attrition (0=No, 1=Yes)")
plt.ylabel("Years Since Last Primotion")
plt.savefig("outputs/promotion_vs_attrition.png")
plt.show()

#Role tenure vs attrition
plt.figure(figsize=(7,4))
sns.boxenplot(x="Attrition", y="YearsInCurrentRole", data=df, palette="Set3")
plt.title("Role Tenure VS Attrition")
plt.savefig("outputs/role_vs_attrition.png")
plt.show()

#Department wise attrition
dept_attrition= df.groupby("Department")["Attrition"].mean().sort_values(ascending=False)
print(dept_attrition)

dept_attrition.plot(kind="bar", figsize=(7,4), color="coral")
plt.title("Attrition Rate By Department")
plt.ylabel("Attrition Rate")
plt.tight_layout()
plt.savefig("outputs/dept_attrition.png")
plt.show()

#Correlation heatmap for all numeric columns
numeric_df= df.select_dtypes(include="number")

plt.figure(figsize=(13,9))
sns.heatmap(numeric_df.corr(), cmap="coolwarm", center=0)
plt.title("Correlation Heatmap")
plt.savefig("outputs/correlation_heatmap.png")
plt.show()

print("EDA done...")