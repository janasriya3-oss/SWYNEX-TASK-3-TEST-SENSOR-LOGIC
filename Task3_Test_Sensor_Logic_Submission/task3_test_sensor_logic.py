import pandas as pd

INPUT = "practice-data.csv"
OUTPUT = "task3-working-output.csv"
RESULTS = "task3-validation-results.csv"
REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]

df = pd.read_csv(INPUT)
errors = []
for i, row in df.iterrows():
    for field in REQUIRED:
        if pd.isna(row[field]) or str(row[field]).strip() == "":
            errors.append(f"Row {i+1}: missing {field}")
    for field in ["value", "threshold"]:
        try:
            number = float(row[field])
            if not 0 <= number <= 100:
                errors.append(f"Row {i+1}: {field} outside documented test range 0..100")
        except (ValueError, TypeError):
            errors.append(f"Row {i+1}: {field} is not numeric")

df["logic_result"] = df.apply(
    lambda r: "ABOVE_THRESHOLD" if r["value"] > r["threshold"] else "WITHIN_THRESHOLD",
    axis=1
)
df.to_csv(OUTPUT, index=False)
print(f"Loaded {len(df)} records.")
print("Validation errors:", errors if errors else "None in supplied dataset.")
print(f"Saved working output to {OUTPUT}")
