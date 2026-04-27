import pandas as pd
import sqlite3

df = pd.DataFrame({
    "OrderID": [1, 2, 3, 4], 
    "Product": ["Laptop", "Mouse", "Laptop", "Keyboard"], 
    "Amount": [1200, 25, 1200, 50]
})
conn = sqlite3.connect(":memory:")
df.to_sql("sales", conn, index=False)

query = """
SELECT Product, SUM(Amount) as TotalRevenue, COUNT(*) as UnitsSold 
FROM sales 
GROUP BY Product 
ORDER BY TotalRevenue DESC
"""
result = pd.read_sql(query, conn)
print("SQL Query Results:")
print(result)
