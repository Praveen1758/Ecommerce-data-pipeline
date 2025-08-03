import mysql.connector

def load_to_mysql(df):
    conn = mysql.connector.connect(
        host="localhost", user="root", password="", database="ecommerce"
    )
    cursor = conn.cursor()

    for _, row in df.iterrows():
        cursor.execute("""
            INSERT INTO sales_analytics (order_id, product_id, user_id, quantity, order_date, price, total_price)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, tuple(row[['order_id', 'product_id', 'user_id', 'quantity', 'order_date', 'price', 'total_price']]))
    
    conn.commit()
    cursor.close()
    conn.close()
