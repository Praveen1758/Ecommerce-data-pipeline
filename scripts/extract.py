import pandas as pd

def extract_products():
    return pd.read_csv('../data/products.csv')

def extract_sales():
    return pd.read_csv('../data/sales.csv')
