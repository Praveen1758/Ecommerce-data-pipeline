def transform_data(products_df, sales_df):
    merged = pd.merge(sales_df, products_df, on='product_id')
    merged['total_price'] = merged['quantity'] * merged['price']
    return merged
