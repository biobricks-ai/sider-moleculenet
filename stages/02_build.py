import pandas as pd
import os
import re

input_path = "download/sider.csv.gz"
output_path = "brick/sider.parquet"

os.makedirs("brick", exist_ok=True)

df = pd.read_csv(input_path)

# Sanitize column names
def clean_col(col):
    if col == 'smiles': return 'smiles'
    # Remove contents in parenthesis e.g. (incl cysts...)
    col = re.sub(r'\(.*?\)', '', col)
    # Replace non-alphanumeric with _
    col = re.sub(r'[^a-zA-Z0-9]', '_', col)
    # Collapse multiple _
    col = re.sub(r'_+', '_', col)
    # Strip trailing _
    col = col.strip('_')
    return col.lower()

df.columns = [clean_col(c) for c in df.columns]

print(f"Columns: {df.columns.tolist()}")

df.to_parquet(output_path, index=False)
print(f"Saved to {output_path} with {len(df)} records")
