import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv("quotes_data_cleaned.csv")

# Display the first 5 records
print("FIRST 5 ROWS:")
print(df.head())

# Display dataset size
print("\nDATASET SHAPE:")
print(df.shape)

# Display column names
print("\nCOLUMN NAMES:")
print(df.columns)

# Display data types
print("\nDATA TYPES:")
print(df.dtypes)
# Check for missing values
print("\nMISSING VALUES:")
print(df.isnull().sum())
# Display records with missing tags
print("\nRECORDS WITH MISSING TAGS:")
print(df[df["Tags"].isnull()])
# Handle missing values
df["Tags"] = df["Tags"].fillna("No Tags")

# Check missing values again
print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())
# Find the most frequent authors
print("\nTOP 10 AUTHORS:")
print(df["Author"].value_counts().head(10))
# Find the most common tags
all_tags = df["Tags"].str.split(",").explode()

all_tags = all_tags.str.strip()

print("\nTOP 10 MOST COMMON TAGS:")
print(all_tags.value_counts().head(10))
# Visualize top 10 authors
top_authors = df["Author"].value_counts().head(10)

plt.figure(figsize=(10, 5))
top_authors.plot(kind="bar")

plt.title("Top 10 Authors by Number of Quotes")
plt.xlabel("Authors")
plt.ylabel("Number of Quotes")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("top_authors.png")
plt.show()
# Visualize top 10 most common tags
top_tags = all_tags.value_counts().head(10)

plt.figure(figsize=(10, 5))
top_tags.plot(kind="bar")

plt.title("Top 10 Most Common Quote Tags")
plt.xlabel("Tags")
plt.ylabel("Frequency")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("top_tags.png")
plt.show()
# Analyse quote lengths
df["Quote_Length"] = df["Quote"].str.len()

print("\nQUOTE LENGTH ANALYSIS:")
print("Average quote length:", df["Quote_Length"].mean())
print("Shortest quote:", df["Quote_Length"].min())
print("Longest quote:", df["Quote_Length"].max())
# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())