import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
from urllib.parse import quote_plus

from llm import generate_sql
from ai_query import execute_query
from insights import generate_insights

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="AI Data Analyst Assistant",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# TITLE
# ==========================================

st.title("📊 AI Data Analyst Assistant")
st.write("Retail Sales Dashboard with AI")

# ==========================================
# DATABASE CONNECTION
# ==========================================

password = quote_plus("Vardhan@9966")

engine = create_engine(
    f"mysql+pymysql://root:{password}@localhost/sales_db"
)

# ==========================================
# LOAD DATA
# ==========================================

query = "SELECT * FROM Retail_Sales_Dataset"

df = pd.read_sql(query, engine)

# ==========================================
# KPI SECTION
# ==========================================

st.subheader("📈 Business Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Revenue",
        f"₹{df['Total Amount'].sum():,.0f}"
    )

with col2:
    st.metric(
        "Transactions",
        len(df)
    )

with col3:
    st.metric(
        "Customers",
        df["Customer ID"].nunique()
    )

with col4:
    st.metric(
        "Average Sale",
        f"₹{df['Total Amount'].mean():,.0f}"
    )

# ==========================================
# DATA TABLE
# ==========================================

st.subheader("📋 Retail Sales Data")

st.dataframe(
    df,
    use_container_width=True
)

# ==========================================
# REVENUE BY CATEGORY
# ==========================================

st.subheader("📦 Revenue by Product Category")

category_sales = (
    df.groupby("Product Category")["Total Amount"]
    .sum()
    .sort_values(ascending=False)
)

st.bar_chart(category_sales)

# ==========================================
# GENDER ANALYSIS
# ==========================================

st.subheader("👨‍👩‍👧 Sales by Gender")

gender_sales = (
    df.groupby("Gender")["Total Amount"]
    .sum()
)

st.bar_chart(gender_sales)

# ==========================================
# MONTHLY TREND
# ==========================================

st.subheader("📅 Monthly Revenue Trend")

df["Date"] = pd.to_datetime(df["Date"])

monthly_sales = (
    df.groupby(
        df["Date"].dt.to_period("M")
    )["Total Amount"]
    .sum()
)

monthly_sales.index = monthly_sales.index.astype(str)

st.line_chart(monthly_sales)

# ==========================================
# AI SECTION
# ==========================================

st.divider()

st.header("🤖 AI Data Analyst")

question = st.text_input(
    "Ask a business question",
    placeholder="Example: Show revenue by product category"
)

if st.button("Analyze"):

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:

        try:

            # Generate SQL
            with st.spinner("Generating SQL..."):

                sql_query = generate_sql(question)
                sql_query = sql_query.replace(
                    "%Y-%m",
                  "%%Y-%%m"
                  )

            st.subheader("Generated SQL")
            

            st.code(
                sql_query,
                language="sql"
            )

            # Execute Query
            result = execute_query(
                sql_query,
                engine
            )

            st.subheader("Results")

            if isinstance(result, pd.DataFrame):

                st.dataframe(
                    result,
                    use_container_width=True
                )

                # Auto Chart
                if len(result.columns) == 2:

                    try:

                        st.subheader("📊 Visualization")

                        st.bar_chart(
                            result.set_index(
                                result.columns[0]
                            )
                        )

                    except:
                        pass

                # AI Insights
                try:

                    insights = generate_insights(result)

                    st.subheader("📈 AI Insights")

                    st.write(insights)

                except Exception as insight_error:

                    st.error(
                        f"Insights Error: {insight_error}"
                    )

            else:

                st.error(result)

        except Exception as e:

            st.error(
                f"Error: {e}"
            )