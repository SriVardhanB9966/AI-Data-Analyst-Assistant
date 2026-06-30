from google import genai

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_sql(question):

    prompt = f"""
You are an expert MySQL query generator.

Database: sales_db

Table: Retail_Sales_Dataset

Columns:
Transaction ID
Date
Customer ID
Gender
Age
Product Category
Quantity
Price per Unit
Total Amount

Rules:
1. Return ONLY SQL.
2. No markdown.
3. No explanation.
4. Do not use DATE_FORMAT.
5. Use MySQL syntax.
3. Do not use DATE_FORMAT.

Question:
{question}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text.strip()