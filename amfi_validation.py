import pandas as pd

fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

master_codes = set(fund_master["amfi_code"])
history_codes = set(nav_history["amfi_code"])

missing_codes = master_codes - history_codes

print("Total codes in fund master:", len(master_codes))
print("Total codes in nav history:", len(history_codes))
print("Missing codes:", len(missing_codes))

if len(missing_codes) > 0:
    print("\nMissing AMFI Codes:")
    print(missing_codes)
else:
    print("\nAll AMFI codes validated successfully.")