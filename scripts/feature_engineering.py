import pandas as pd

def add_features(df):
    # Convert dates
    df['order_date'] = pd.to_datetime(df['order_date'])
    df['ship_date'] = pd.to_datetime(df['ship_date'])

    # Time features
    df['year'] = df['order_date'].dt.year
    df['month'] = df['order_date'].dt.month
    df['quarter'] = df['order_date'].dt.quarter

    # Profitability
    df['profit_margin'] = df['profit'] / df['sales'].replace(0, 1)
    df['is_loss'] = df['profit'] < 0

    df['profit_category'] = pd.qcut(df['profit'], q=4, labels=['Low', 'Medium', 'High', 'Very High'])

    # Discount
    df['discount_level'] = pd.cut(
        df['discount'],
        bins=[0, 0.2, 0.5, 1],
        labels=['Low', 'Medium', 'High']
    )

    # Customer features
    order_count = df.groupby('customer_name')['order_id'].count()
    df['customer_orders'] = df['customer_name'].map(order_count)

    customer_sales = df.groupby('customer_name')['sales'].sum()
    df['customer_value'] = df['customer_name'].map(customer_sales)

    # Region features
    region_sales = df.groupby('region')['sales'].sum()
    df['region_sales_share'] = df['region'].map(region_sales) / df['sales'].sum()

    region_profit = df.groupby('region')['profit'].mean()
    df['region_avg_profit'] = df['region'].map(region_profit)

    # Operations
    df['ship_delay'] = (df['ship_date'] - df['order_date']).dt.days

    # Segmentation
    df['value_category'] = pd.qcut(
        df['sales'],
        q=3,
        labels=['Low', 'Medium', 'High'],
        duplicates='drop'
    )

    df['order_size'] = df['quantity']

    return df