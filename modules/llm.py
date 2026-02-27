import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

# Create Groq client
client = Groq(api_key=api_key)


def generate_explanation(raw_text, language="English"):

    prompt = f"""
You are a medical prescription interpreter.

From the OCR text below, extract ONLY:

1. Disease / condition the patient is suffering from.
2. For each medicine:
   - Medicine name
   - Dosage (how many mg / how many tablets)
   - When to take (morning/night/before food/after food)
   - Duration (number of days)

STRICT RULES:
- DO NOT include patient name, age, phone number, hospital details.
- DO NOT include explanations like "Based on OCR text".
- DO NOT add extra commentary.
- Output must contain ONLY disease and medication instructions.
- Keep it clean and structured.
- If language is Hindi, use ONLY proper Hindi Devanagari script.
- If language is Telugu, use ONLY Telugu script.
- If English, use English.

Output format:

Disease:
<disease name>

Medications:
1. <Medicine Name> – <Dosage> – <When to take> – <Duration>
2. <Medicine Name> – <Dosage> – <When to take> – <Duration>

Respond strictly in {language}.

OCR Text:
{raw_text}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,
    )

    return response.choices[0].message.content