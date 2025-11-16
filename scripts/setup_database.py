import sqlite3
import pandas as pd
import os

def create_database():
    # Create Database
    conn = sqlite3.connect("../database/ecommerce_supply_chain.db")

    # Map your actual CSV file to database tables
    import pandas as pd

    # Check first few rows of each file
    files = [
        "df_Orders.csv",
        "df_Customers.csv",
        "df_Products.csv"
    ]

    for f in files:
        path = f"../data/Ecommerce_Order_Dataset/train/{f}"
        print(f"\n=== {f} ===")
        try:
            df = pd.read_csv(path, nrows=3)
            print("Columns:", list(df.columns))
            print("Shape:", df.shape)
            print(df)
        except Exception as e:
            print("Error:", e)
    print("\n=== df_OrderItems.csv ===")
    try:
        df_oi = pd.read_csv("../data/Ecommerce_Order_Dataset/train/df_OrderItems.csv", nrows=3)
        print("Columns:", list(df_oi.columns))
        print(df_oi)
    except Exception as e:
        print("Error:", e)

    csv_to_table= {
        'df_Orders.csv' : 'orders',
        'df_Customers.csv' : 'customers',
        'df_Products.csv' : 'products',
        'df_OrderItems.csv' : 'order_items',
        'df_Payments.csv' : 'payments'
    }

    # Load each CSV and create table
    for csv_file, table_name in csv_to_table.items():
        if os.path.exists(f"../data/Ecommerce_Order_Dataset/train/{csv_file}"):
            print(f" Loading {csv_file} as {table_name}...")
            df = pd.read_csv(f"../data/Ecommerce_Order_Dataset/train/{csv_file}")
            df.to_sql(table_name, conn, if_exists='replace', index=False)
            print(f" - Loaded {len(df)} rows")
        else:
            print(f" {csv_file} not found - skipping")

    print("Database created successfully!")

    # show table overview
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()
    print("\ntables in database:")
    for table in tables:
        cursor.execute(f"SELECT COUNT(*) FROM {table[0]}")
        count = cursor.fetchone()[0]
       # print(f" {table[0]} : {count} rows")

    conn.close()


if __name__ == "__main__":
    create_database()


















