import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
np.random.seed(42)

OUTPUT_FOLDER = Path("output")
CHART_FOLDER = OUTPUT_FOLDER / "charts"

OUTPUT_FOLDER.mkdir(exist_ok=True)
CHART_FOLDER.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")

print("=" * 60)
print("       POPULATION DATA ANALYSIS PROJECT")
print("=" * 60)
number_of_records = 10000

age = np.random.normal(
    loc=35,
    scale=18,
    size=number_of_records
)

age = np.clip(age, 1, 90).astype(int)

gender = np.random.choice(
    ["Male", "Female", "Other"],
    size=number_of_records,
    p=[0.49, 0.49, 0.02]
)

regions = np.random.choice(
    ["North", "South", "East", "West", "Central"],
    size=number_of_records
)

education = np.random.choice(
    ["School", "Graduate", "Postgraduate", "Other"],
    size=number_of_records
)

population_data = pd.DataFrame({
    "Person_ID": range(1, number_of_records + 1),
    "Age": age,
    "Gender": gender,
    "Region": regions,
    "Education": education
})

print("\nDataset generated successfully!")
csv_path = OUTPUT_FOLDER / "population_dataset.csv"

population_data.to_csv(csv_path, index=False)

print("\nDataset saved:", csv_path)
print("\nFIRST 10 RECORDS:")
print(population_data.head(10))

print("\nDATASET SHAPE:")
print(population_data.shape)

print("\nDATASET INFORMATION:")
population_data.info()

print("\nSTATISTICAL SUMMARY:")
print(population_data.describe())
print("\nMISSING VALUES:")
print(population_data.isnull().sum())
plt.figure(figsize=(10, 6))

sns.histplot(
    data=population_data,
    x="Age",
    bins=20,
    kde=True
)

plt.title("Population Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of People")

plt.savefig(
    CHART_FOLDER / "age_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.figure(figsize=(9, 6))

gender_counts = population_data["Gender"].value_counts()

sns.barplot(
    x=gender_counts.index,
    y=gender_counts.values
)

plt.title("Population Distribution by Gender")
plt.xlabel("Gender")
plt.ylabel("Number of People")

for i, value in enumerate(gender_counts.values):
    plt.text(i, value + 20, str(value), ha="center")

plt.savefig(
    CHART_FOLDER / "gender_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
bins = [0, 18, 30, 45, 60, 91]

labels = [
    "0-18",
    "19-30",
    "31-45",
    "46-60",
    "61-90"
]

population_data["Age_Group"] = pd.cut(
    population_data["Age"],
    bins=bins,
    labels=labels
)

age_group_counts = population_data["Age_Group"].value_counts(
    sort=False
)

plt.figure(figsize=(10, 6))

sns.barplot(
    x=age_group_counts.index.astype(str),
    y=age_group_counts.values
)

plt.title("Population Distribution by Age Group")
plt.xlabel("Age Groups")
plt.ylabel("Number of People")

plt.savefig(
    CHART_FOLDER / "age_group_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

plt.figure(figsize=(10, 6))

sns.histplot(
    data=population_data,
    x="Age",
    hue="Gender",
    bins=20,
    multiple="stack"
)

plt.title("Age Distribution by Gender")
plt.xlabel("Age")
plt.ylabel("Number of People")

plt.savefig(
    CHART_FOLDER / "age_gender_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.figure(figsize=(10, 6))

region_counts = population_data["Region"].value_counts()

sns.barplot(
    x=region_counts.index,
    y=region_counts.values
)

plt.title("Population Distribution by Region")
plt.xlabel("Region")
plt.ylabel("Number of People")

plt.savefig(
    CHART_FOLDER / "region_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.figure(figsize=(10, 6))

education_counts = population_data["Education"].value_counts()

sns.barplot(
    x=education_counts.index,
    y=education_counts.values
)

plt.title("Population Distribution by Education")
plt.xlabel("Education Level")
plt.ylabel("Number of People")

plt.savefig(
    CHART_FOLDER / "education_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.figure(figsize=(9, 6))

sns.boxplot(
    data=population_data,
    x="Gender",
    y="Age"
)

plt.title("Age Comparison by Gender")
plt.xlabel("Gender")
plt.ylabel("Age")

plt.savefig(
    CHART_FOLDER / "age_gender_boxplot.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
report = []

report.append("POPULATION DATA ANALYSIS REPORT")
report.append("=" * 40)

report.append(
    f"Total Population: {len(population_data)}"
)

report.append(
    f"Average Age: {population_data['Age'].mean():.2f}"
)

report.append(
    f"Median Age: {population_data['Age'].median():.2f}"
)

report.append(
    f"Minimum Age: {population_data['Age'].min()}"
)

report.append(
    f"Maximum Age: {population_data['Age'].max()}"
)

report.append("\nGender Distribution:")

report.append(gender_counts.to_string())

report.append("\nAge Group Distribution:")

report.append(age_group_counts.to_string())

report.append("\nRegional Distribution:")

report.append(region_counts.to_string())

report_text = "\n".join(report)

report_path = OUTPUT_FOLDER / "analysis_report.txt"

with open(report_path, "w", encoding="utf-8") as file:
    file.write(report_text)

print("\n" + report_text)

print("\n" + "=" * 60)
print("PROJECT COMPLETED SUCCESSFULLY!")
print("=" * 60)
print("\nGenerated Files:")
print("1. population_dataset.csv")
print("2. age_distribution.png")
print("3. gender_distribution.png")
print("4. age_group_distribution.png")
print("5. age_gender_distribution.png")
print("6. region_distribution.png")
print("7. education_distribution.png")
print("8. age_gender_boxplot.png")
print("9. analysis_report.txt")

print("\nAll files are available inside the output folder.")