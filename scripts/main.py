from sql_analysis import *

df = pd.read_csv("C:/Projects/Global_Superstore_Sales_Analysis/data/SuperStoreOrders - SuperStoreOrders.csv")

conn = create_database(df)

analyze_region_sql(conn)
analyze_sales_sql(conn)
analyze_profitability_sql(conn)
analyze_customer_sql(conn)
analyze_operations_sql(conn)
analyze_losses_sql(conn)

conn.close()