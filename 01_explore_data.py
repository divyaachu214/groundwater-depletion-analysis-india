
import pandas as pd
from pathlib import Path

data_folder = Path("data/raw")
csv_files = list(data_folder.glob("*.csv"))

if len(csv_files) == 0:
    print("CSV file not found!")
else:
   
    df = pd.read_csv(csv_files[0])

    print("\nFIRST 10 ROWS")
    print(df.head(10).to_string())

    print("\nDATASET SIZE")
    print("Rows and Columns:", df.shape)


    print("\nCOLUMN NAMES")
    print(df.columns.tolist())

    print("\nDATASET LOADED SUCCESSFULLY!")
print("\nTOTAL ROWS AND COLUMNS")
print(df.shape)

print("\nALL COLUMN NAMES")
for column in df.columns:
    print(column)
    print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDATA TYPES")
print(df.dtypes)
print("\nGROUNDWATER STATISTICAL SUMMARY")
print(df.describe())
print("\nTOP 5 STATES WITH HIGHEST GROUNDWATER EXTRACTION")

top_states = df.sort_values(
    by="Stage of GW extraction (%)",
    ascending=False
)

print(top_states[["Name of State/UT", "Stage of GW extraction (%)"]].head(5))
import matplotlib.pyplot as plt

top_5 = df.sort_values(
    by="Stage of GW extraction (%)",
    ascending=False
).head(5)

plt.figure(figsize=(10, 6))

plt.bar(
    top_5["Name of State/UT"],
    top_5["Stage of GW extraction (%)"]
)

plt.title("Top 5 States by Groundwater Extraction")
plt.xlabel("States")
plt.ylabel("Groundwater Extraction (%)")
plt.xticks(rotation=45)

plt.tight_layout()

plt.savefig("outputs/groundwater_extraction.png", dpi=300, bbox_inches="tight")
plt.show()

print("\nSTATISTICAL SUMMARY")
print(df.describe())


print("\nMISSING VALUES")
print(df.isnull().sum())
# STEP 13: REMOVE DUPLICATES

print("\nBEFORE REMOVING DUPLICATES")
print(df.shape)

df = df.drop_duplicates()

print("\nAFTER REMOVING DUPLICATES")
print(df.shape)

print("\nDUPLICATES REMOVED SUCCESSFULLY!")
average_extraction = df["Stage of GW extraction (%)"].mean()
print("\nAVERAGE GROUNDWATER EXTRACTION")
print(round(average_extraction, 2), "%")
highest = df.loc[df["Stage of GW extraction (%)"].idxmax()]
lowest = df.loc[df["Stage of GW extraction (%)"].idxmin()]
print("\nHIGHEST GROUNDWATER EXTRACTION")
print(highest["Name of State/UT"])
print(highest["Stage of GW extraction (%)"], "%")
print("\nLOWEST GROUNDWATER EXTRACTION")
print(lowest["Name of State/UT"])
print(lowest["Stage of GW extraction (%)"], "%")
# STEP 18: STATE-WISE COMPARISON

state_comparison = df[
    ["Name of State/UT", "Stage of GW extraction (%)"]
].sort_values(
    by="Stage of GW extraction (%)",
    ascending=True
)

print("\nSTATE-WISE GROUNDWATER EXTRACTION")
print(state_comparison.to_string(index=False))
# STEP 19: HORIZONTAL BAR GRAPH

state_data = df.sort_values(
    by="Stage of GW extraction (%)",
    ascending=False
)

plt.figure(figsize=(12, 8))

plt.barh(
    state_data["Name of State/UT"],
    state_data["Stage of GW extraction (%)"]
)

plt.title("State-wise Groundwater Extraction in India")
plt.xlabel("Groundwater Extraction (%)")
plt.ylabel("States")

plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("outputs/state_wise_comparison.png", dpi=300, bbox_inches="tight")
plt.show()
# STEP 19: STATE-WISE HORIZONTAL GRAPH

plt.figure(figsize=(12, 8))

plt.barh(
    df["Name of State/UT"],
    df["Stage of GW extraction (%)"],
    color="teal"
)

plt.title("Groundwater Extraction Across Indian States")
plt.xlabel("Groundwater Extraction (%)")
plt.ylabel("States")

plt.tight_layout()
plt.show()
# STEP 20: CORRELATION ANALYSIS

numeric_data = df.select_dtypes(include="number")

correlation = numeric_data.corr()

print("\nGROUNDWATER CORRELATION ANALYSIS")
print(correlation)
# STEP 21: CORRELATION HEATMAP

import seaborn as sns

numeric_data = df.select_dtypes(include="number")

plt.figure(figsize=(12, 8))

sns.heatmap(
    numeric_data.corr(),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"
)

plt.title("Groundwater Data Correlation Heatmap")
plt.tight_layout()
plt.show()
# STEP 22: RESEARCH FINDINGS

print("\n" + "="*45)
print("GROUNDWATER RESEARCH FINDINGS")
print("="*45)

print("\nTotal States/UTs:", df["Name of State/UT"].nunique())

print(
    "\nAverage Groundwater Extraction:",
    round(df["Stage of GW extraction (%)"].mean(), 2), "%"
)

print(
    "\nHighest Extraction State:",
    df.loc[df["Stage of GW extraction (%)"].idxmax(), "Name of State/UT"]
)

print(
    "\nLowest Extraction State:",
    df.loc[df["Stage of GW extraction (%)"].idxmin(), "Name of State/UT"]
)

print("\nRESEARCH ANALYSIS COMPLETED!")