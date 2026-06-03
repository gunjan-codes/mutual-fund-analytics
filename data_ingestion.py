import pandas as pd
import os

folder_path = "data/raw"

csv_files = [f for f in os.listdir(folder_path) if f.endswith(".csv")]

print(f"Found {len(csv_files)} CSV files\n")

for file in csv_files:
    print("=" * 60)
    print("Dataset:", file)

    file_path = os.path.join(folder_path, file)

    try:
        df = pd.read_csv(file_path)

        print("\nShape:")
        print(df.shape)

        print("\nData Types:")
        print(df.dtypes)

        print("\nFirst 5 Rows:")
        print(df.head())
        print("\nInfo:")
        print(df.info())

    except Exception as e:
        print(f"Error reading {file}: {e}")

    print("\n")