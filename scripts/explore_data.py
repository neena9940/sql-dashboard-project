import pandas as pd
import os

# List all files in data folder
data_files = os.listdir("../data/Ecommerce_Order_Dataset/train")
print("Available files:")
for file in data_files:
    if file.endswith(".csv"):
        print (f"{file}")

# Check the structure of each file
for file in data_files:
    if file.endswith(".csv"):
        df = pd.read_csv(f"../data/Ecommerce_Order_Dataset/train/{file}")
        print(f"Shape: {df.shape}")
        print(f"Columns: {df.columns}")
        print(f"First few Rows: {df.head(2)}")