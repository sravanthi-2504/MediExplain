import os
from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_explanation(raw_text, language="English"):

    prompt = f"""
You are a medical assistant.

Below is raw OCR text extracted from a hospital prescription.
It may contain hospital headers and noise.

Your job:
1. Identify only the actual medicines and instructions.
2. Understand what the doctor wants the patient to do.
3. Generate a simple, clear explanation for the patient.
4. Ignore hospital address, registration details, phone numbers.
5. Respond only in {language}.
6. Keep explanation short and easy to understand.

OCR Text:
{raw_text}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
    )

    return response.choices[0].message.content