import pandas as pd

def clean(input_file, output_file):
    df = pd.read_csv(input_file)
    print("Rows before:", len(df))

    df = df.dropna(how="all")
    df["Name"] = df["Name"].str.strip().str.title()
    df["Email"] = df["Email"].str.strip().str.lower()
    df["City"] = df["City"].str.strip().str.title()
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce").astype("Int64")

    valid = df["Email"].str.contains(r"^[\w.+-]+@[\w-]+\.[\w.]+$", na=False)
    print("Invalid emails removed:", (~valid).sum())
    df = df[valid]

    df = df.drop_duplicates()
    df.to_csv(output_file, index=False)

    print("Rows after:", len(df))
    print(df)

input_path = input("Enter CSV file path: ").strip()
output_path = input_path.replace(".csv", "_clean.csv")
clean(input_path, output_path)