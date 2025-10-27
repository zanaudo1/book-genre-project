import pandas as pd, os

# Load processed CSV (before cleaning so labels are intact)
df = pd.read_csv("data/processed/books.csv")

# Count titles per label
counts = df["label"].value_counts().reset_index()
counts.columns = ["label", "count"]

# Save summary
os.makedirs("logs", exist_ok=True)
counts.to_csv("logs/summary.csv", index=False)

print("Books per genre:")
print(counts.to_string(index=False))
