import pandas as pd
import glob
import os
import json

base_dir = "/Users/lap60488/Downloads/260417_CTP1 ASO + GG + ASA/data keywords"

files = glob.glob(os.path.join(base_dir, "*.csv"))

print("CSV Files found:")
for f in files:
    print(os.path.basename(f))

# Let's peek at the headers of the main "(and)" and "(ios)" files
and_file = os.path.join(base_dir, "(and) data-ai_Intelligence_ASO_Keywords_-_Keywords_Analysis_2026-01-16_2026-04-15.csv")
ios_file = os.path.join(base_dir, "(ios) data-ai_Intelligence_Single_table_report_2026-03-17_2026-04-15.csv")

if os.path.exists(and_file):
    df = pd.read_csv(and_file, nrows=5)
    print("\nAndroid columns:", df.columns.tolist())
    
if os.path.exists(ios_file):
    try:
        df2 = pd.read_csv(ios_file, nrows=5)
        print("\niOS columns:", df2.columns.tolist())
    except Exception as e:
        print("Error reading iOS file", e)

