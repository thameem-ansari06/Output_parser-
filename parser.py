import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Load API key properly
GROQ_API_KEY = os.getenv("GROQ_API_KEY")


def extract_structured_data(text):

    prompt = f"""
    Extract name, age, email, salary and city from the text.
    Return ONLY valid JSON in this exact format:

    {{
        "name": "",
        "age": "",
        "email": "",
        "city": "",
        "salary": ""
    }}

    Text:
    {text}
    """

    response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.1
    )

    output = response.choices[0].message.content.strip()

    # Remove markdown code blocks if present
    cleaned = output.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return {
            "error": "Model did not return valid JSON",
            "raw_output": output
        }