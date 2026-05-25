import pandas as pd

#https://www.kaggle.com/datasets/thuandao/superstore-sales-analytics
df= pd.read_csv(r"C:\Projects\Global_Superstore_Sales_Analysis\data\SuperStoreOrders - SuperStoreOrders.csv")

#Display Basic info
print(df.info())
print(df.head())
print(df.isnull().sum())
missing_percent = df.isnull().mean() * 100
print(missing_percent)
print(df.dtypes)
def clean_data(df):
    print("Starting Data Cleaning...")

    # Standardize column names FIRST
    df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')

    # Convert Sales to numeric
    df['sales'] = pd.to_numeric(
        df['sales'].astype(str).str.replace(',', ''), 
        errors='coerce'
    )
    df = df.dropna(subset=['sales'])

    # Convert dates
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    df['ship_date'] = pd.to_datetime(df['ship_date'], errors='coerce')

    df['segment'] = df['segment'].str.strip()
    df['region'] = df['region'].str.strip()

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove invalid values
    df = df[df['sales'] >= 0]

    # Clean text columns
    df['category'] = df['category'].str.strip()

    # Logical validation
    df = df[df['ship_date'] >= df['order_date']]

    print("Cleaning Completed")
    return df