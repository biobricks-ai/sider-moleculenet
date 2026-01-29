import requests
import os

url = "https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/sider.csv.gz"
output_path = "download/sider.csv.gz"

os.makedirs("download", exist_ok=True)

print(f"Downloading {url}...")
response = requests.get(url, stream=True)
response.raise_for_status()

with open(output_path, "wb") as f:
    for chunk in response.iter_content(chunk_size=8192):
        f.write(chunk)

print(f"Saved to {output_path}")
