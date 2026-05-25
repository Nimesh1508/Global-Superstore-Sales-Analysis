import matplotlib.pyplot as plt
import seaborn as sns
import os
import pandas as pd
from data_cleaning import clean_data
from feature_engineering import add_features
from utils import load_data

def analyze_sales(data):
    sales = data.groupby('month')['sales'].sum()
    plt.figure(figsize=(10,6))
    sns.lineplot(x=sales.index, y=sales.values, marker='o', color='red')
    plt.title('Monthly Sales Trend')
    plt.xlabel('Month')
    plt.ylabel('Sales')
    plt.savefig("Global_Superstore_Sales_Analysis\\dashboard\\sales_trend.png")
    plt.show()
    print("Insight: Sales trend shows seasonal patterns and peak months.")

def analyze_profitability(data):
    result = data.groupby('profit_category')['profit'].sum()
    plt.figure(figsize=(8,5))
    sns.barplot(x=result.index, y=result.values, palette='viridis', color='green')
    plt.title('Total Profit by Category')
    plt.xlabel('Profit Category')
    plt.ylabel('Total Profit')
    plt.tight_layout()
    plt.savefig("Global_Superstore_Sales_Analysis\\dashboard\\profit_by_category.png")
    plt.show()
    print("Insight: Some categories contribute more profit than others.")

def analyze_correlation(data):
    plt.figure(figsize=(8,6))
    sns.heatmap(data[['sales','profit','discount','ship_delay']].corr(), annot=True,
    cmap='coolwarm', fmt='.2f', linewidths=0.5)
    plt.title('Feature Correlation')
    plt.tight_layout()
    plt.savefig("Global_Superstore_Sales_Analysis\\dashboard\\correlation.png")
    plt.show()
    print("Insight: Sales and profit are positively correlated, while discount and ship delay are negatively correlated.")

def analyze_customer(data):
    top_customers = data.groupby('customer_name')['sales'].sum().sort_values(ascending=False).head(10)
    plt.figure(figsize=(10,6))
    top_customers.plot(kind='bar')
    plt.title('Top 10 Customers by Sales')
    plt.xlabel('Customer Name', rotation=30)
    plt.ylabel('Total Sales')
    plt.savefig("Global_Superstore_Sales_Analysis\\dashboard\\top_customers.png")
    plt.show()
    print("Insight: Few customers contribute a large portion of revenue.")

def analyze_region(data):
    region = data.groupby('region')[['sales','profit']].sum()
    region.plot(kind='bar', figsize=(10,6))
    plt.title('Sales and Profit by Region')
    plt.xlabel('Region', rotation=30)
    plt.ylabel('Total sales/profit')
    plt.savefig("Global_Superstore_Sales_Analysis\\dashboard\\region_sales_profit.png")
    plt.show()
    print("Insight: Some regions have high sales but lower profit margins.")

def analyze_operations(data):
    plt.figure(figsize=(10,6))
    sns.regplot(x='ship_delay', y='profit', data=data, scatter_kws={'alpha':0.3}, color='brown', line_kws={'color':'black'})
    plt.title('Shipping Delay vs Profit')
    plt.xlabel('Ship Delay (days)')
    plt.ylabel('Profit')
    plt.tight_layout()
    plt.savefig("Global_Superstore_Sales_Analysis\\dashboard\\shipping_delay.png")
    plt.show()

    print("Insight: The regression line helps identify whether longer shipping delays reduce profitability.")
def analyze_losses(data):
    loss_summary = pd.crosstab(data['discount_level'], data['is_loss'], normalize='index') * 100
    loss_summary.plot(kind='bar', figsize=(8,5), color=['blue', 'orange'])
    plt.title('Loss Percentage by Discount Level')
    plt.xlabel('Discount Level')
    plt.ylabel('Percentage')
    plt.tight_layout()
    plt.savefig("Global_Superstore_Sales_Analysis\\dashboard\\loss_by_discount.png")
    plt.show()
    print("Insight: Higher discount levels may lead to more losses.")

def main():
    
    print("Running EDA Analysis...")
    os.makedirs("dashboard", exist_ok=True)
    data = load_data(r"C:\Projects\Global_Superstore_Sales_Analysis\data\SuperStoreOrders - SuperStoreOrders.csv")
    data = clean_data(data)
    data = add_features(data)
    analyze_sales(data)
    analyze_profitability(data)
    analyze_correlation(data)
    analyze_customer(data)
    analyze_region(data)
    analyze_operations(data)
    analyze_losses(data)
    
if __name__ == "__main__":
    main()