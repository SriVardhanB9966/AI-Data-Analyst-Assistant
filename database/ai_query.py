import pandas as pd

def execute_query(sql_query, engine):
    try:
        result = pd.read_sql(sql_query, engine)
        return result
    except Exception as e:
        return str(e)