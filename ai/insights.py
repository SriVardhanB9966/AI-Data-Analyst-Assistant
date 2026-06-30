from google import genai

client = genai.Client(
    api_key="YOUR_ACTUAL_API_KEY"
)

def generate_insights(df):

    data = df.head(20).to_string()

    prompt = f"""
Analyze this business data
and provide insights:

{data}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text