import pandas as pd
import mysql.connector

# Step 1: Load CSVs
products_df = pd.read_csv('data/products.csv')
sales_df = pd.read_csv('data/sales.csv')

# Step 2: Merge and Transform
merged_df = pd.merge(sales_df, products_df, on='product_id')
merged_df['total_price'] = merged_df['quantity'] * merged_df['price']

# Step 3: Connect to MySQL
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",           # Leave empty for XAMPP
        database="ecommerce"
    )
    cursor = conn.cursor()

    # Step 4: Insert rows into MySQL
    for _, row in merged_df.iterrows():
        cursor.execute("""
            INSERT INTO sales_analytics (
                order_id, product_id, user_id,
                quantity, order_date, price, total_price
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            int(row['order_id']),
            int(row['product_id']),
            row['user_id'],
            int(row['quantity']),
            row['order_date'],
            float(row['price']),
            float(row['total_price'])
        ))

    conn.commit()
    print("✅ Data inserted successfully into MySQL!")

except mysql.connector.Error as err:
    print(f"❌ MySQL Error: {err}")
finally:
    if conn.is_connected():
        cursor.close()
        conn.close()
