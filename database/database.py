from sqlalchemy import create_engine
import pandas as pd
from urllib.parse import quote_plus

# MySQL Password
password = quote_plus("Vardhan@9966")

# Database Connection
engine = create_engine(
    f"mysql+pymysql://root:{password}@localhost/sales_db"
)

try:
    print("Connecting to MySQL...")

    # Test Query
    query = "SELECT * FROM Retail_Sales_Dataset"

    df = pd.read_sql(query, engine)

    print("Connection Successful!")
    print(f"Total Rows: {len(df)}")
    print("\nData:\n")
    print(df)

except Exception as e:
    print("Error:")
    print(e)