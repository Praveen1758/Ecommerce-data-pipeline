from scripts.extract import extract_products, extract_sales
from scripts.transform import transform_data
from scripts.load import load_to_mysql

products_df = extract_products()
sales_df = extract_sales()
transformed_df = transform_data(products_df, sales_df)
load_to_mysql(transformed_df)
