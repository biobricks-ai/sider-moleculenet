import pandas as pd
import json
import os
import sys

def validate():
    print("Running validation...")
    
    # Check parquet
    if not os.path.exists("brick/sider.parquet"):
        print("Error: brick/sider.parquet missing")
        sys.exit(1)
        
    df = pd.read_parquet("brick/sider.parquet")
    print(f"Loaded parquet with {len(df)} rows and {len(df.columns)} columns")
    
    # Check metadata files
    for f in [".bb/brick.jsonld", ".bb/provenance.jsonld", ".bb/datapackage.json"]:
        if not os.path.exists(f):
            print(f"Error: {f} missing")
            sys.exit(1)
        with open(f, "r") as fp:
            try:
                json.load(fp)
            except Exception as e:
                print(f"Error: {f} is not valid JSON: {e}")
                sys.exit(1)
                
    # Check datapackage columns match parquet
    with open(".bb/datapackage.json", "r") as fp:
        dp = json.load(fp)
        
    dp_cols = [c["name"] for c in dp["tables"][0]["tableSchema"]["columns"]]
    pq_cols = df.columns.tolist()
    
    if set(dp_cols) != set(pq_cols):
        print("Error: Column mismatch between datapackage and parquet")
        print(f"In DP but not PQ: {set(dp_cols) - set(pq_cols)}")
        print(f"In PQ but not DP: {set(pq_cols) - set(dp_cols)}")
        sys.exit(1)
        
    print("Validation passed!")

if __name__ == "__main__":
    validate()
