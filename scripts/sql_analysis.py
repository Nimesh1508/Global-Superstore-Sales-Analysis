import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

os.makedirs("dashboard_sql", exist_ok=True)


def create_database(df):

    conn = sqlite3.connect('superstore_sales.db')
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    df['ship_date'] = pd.to_datetime(df['ship_date'], errors='coerce')
    df['month'] = df['order_date'].dt.strftime('%b')
    df['profit_category'] = pd.qcut(df['profit'], q=4, labels=['Low', 'Medium', 'High', 'Very High'])
    df['ship_delay'] = (df['ship_date'] - df['order_date']).dt.days
    df['is_loss'] = df['profit'] < 0
    df['discount_level'] = pd.cut(
        df['discount'],
        bins=[0, 0.2, 0.5, 1],
        labels=['Low', 'Medium', 'High']
    )
    df.to_sql(
        'sales_data',
        conn,
        if_exists='replace',
        index=False
    )

    return conn


def analyze_region_sql(conn):

    query = """
    SELECT region,
           SUM(sales) AS total_sales,
           SUM(profit) AS total_profit
    FROM sales_data
    GROUP BY region
    """

    region_data = pd.read_sql(query, conn)

    region_data.plot(
        x='region',
        y=['total_sales', 'total_profit'],
        kind='bar',
        figsize=(10,6),
        color=['red', 'blue']
    )

    plt.title('Sales and Profit by Region (SQL)')
    plt.xlabel('Region')
    plt.ylabel('Total Sales / Profit')
    plt.tight_layout()
    plt.savefig("dashboard_sql\\region_sales_profit.png")
    plt.show()

def analyze_sales_sql(conn):

    query = """
    SELECT month,
          SUM(sales) AS total_sales
    FROM sales_data
    GROUP BY month
    ORDER BY month;
    """

    sales = pd.read_sql(query, conn)

    plt.figure(figsize=(10,6))

    sns.lineplot(
        x='month',
        y='total_sales',
        data=sales,
        marker='o',
        color='red'
    )

    plt.title('Monthly Sales Trend (SQL)')
    plt.xlabel('Month')
    plt.ylabel('Sales')
    plt.tight_layout()
    plt.savefig("dashboard_sql\\sales_trend.png")
    plt.show()

def analyze_profitability_sql(conn):

    query = """
    SELECT profit_category,
          SUM(profit) AS total_profit
    FROM sales_data
    GROUP BY profit_category;
    """

    result = pd.read_sql(query, conn)

    plt.figure(figsize=(8,5))

    sns.barplot(
    x='profit_category',
    y='total_profit',
    data=result,
        color='steelblue'
  )
    plt.title('Total Profit by Category (SQL)')
    plt.xlabel('Profit Category')
    plt.ylabel('Total Profit')
    plt.tight_layout()
    plt.savefig("dashboard_sql\\profit_by_category.png")
    plt.show()

def analyze_customer_sql(conn):

    query = """
    SELECT customer_name,
           SUM(sales) AS total_sales
    FROM sales_data
    GROUP BY customer_name
    ORDER BY total_sales DESC
    LIMIT 10;
    """

    result = pd.read_sql(query, conn)

    plt.figure(figsize=(10,6))

    sns.barplot(
        x='total_sales',
        y='customer_name',
        data=result,
        orient='h',
        palette='viridis',
        hue='customer_name',
    )

    plt.title('Top 10 Customers (SQL)')
    plt.xlabel('Total Sales')
    plt.ylabel('Customer Name')
    plt.tight_layout()
    plt.savefig("dashboard_sql\\top_customers.png")
    plt.show()

def analyze_operations_sql(conn):

    query = """
    SELECT ship_delay,
           AVG(profit) AS avg_profit
    FROM sales_data
    GROUP BY ship_delay;
    """

    data = pd.read_sql(query, conn)

    sns.regplot(
        x='ship_delay',
        y='avg_profit',
        data=data,
        color='brown'
    )

    plt.title('Shipping Delay vs Profit (SQL)')
    plt.xlabel('Ship Delay (days)')
    plt.ylabel('Average Profit')
    plt.tight_layout()
    plt.savefig("dashboard_sql\\shipping_delay.png")
    plt.show()

def analyze_losses_sql(conn):

    query = """
    SELECT discount_level,
           is_loss,
           COUNT(*) AS count
    FROM sales_data
    GROUP BY discount_level, is_loss;
    """
    data = pd.read_sql(query, conn)
    pivot_df = data.pivot_table(
    index='discount_level',
    columns='is_loss',
    values='count',
    fill_value=0
    )

    pivot_df.plot(kind='bar')

    plt.title('Loss by Discount Level (SQL)')
    plt.xlabel('Discount Level')
    plt.ylabel('Count') 
    plt.tight_layout()
    plt.savefig("dashboard_sql\\loss_by_discount.png")
    plt.show()