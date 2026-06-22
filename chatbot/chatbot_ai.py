from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

def ask(df, question):

    summary = f"""
Top appliance: {df.groupby('appliance')['energy'].sum().idxmax()}
Peak hour: {df.groupby('hour')['energy'].sum().idxmax()}
"""

    prompt = f"{summary}\nUser: {question}"

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return res.choices[0].message.content