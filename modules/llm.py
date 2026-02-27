# modules/llm.py
# Sends image DIRECTLY to vision LLM — no OCR needed
# pip install groq python-dotenv pillow

import os
import base64
import io
from dotenv import load_dotenv
from groq import Groq
from PIL import Image

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=api_key)


def _image_to_base64(image: Image.Image) -> str:
    buf = io.BytesIO()
    if image.mode in ("RGBA", "P", "L"):
        image = image.convert("RGB")
    image.save(buf, format="JPEG", quality=95)
    return base64.b64encode(buf.getvalue()).decode("utf-8")


def generate_explanation(raw_text: str, language: str = "English", image: Image.Image = None) -> str:

    system = f"""You are a doctor's assistant who reads handwritten Indian medical prescriptions and explains them to patients.
You write in {language} — Hindi in Devanagari script, Telugu in Telugu script.
Medicine names always stay in English letters.
You NEVER add notes, disclaimers, correction logs, or extra commentary.
You understand these abbreviations:
BD/bd = twice daily | OD/od = once daily | TDS/tds = three times daily
1-0-1 = morning and night | 1-0-0 = morning only | 0-0-1 = night only | 1-1-1 = three times daily
Tab/T. = tablet | Cap = capsule | Inj/amp = injection | stat = immediately
AC = before food | PC = after food | HS = bedtime | BBF = before breakfast
Adv = advised | x 5days = for 5 days | c/o = complaint of | HTN = high blood pressure"""

    task = f"""Read this handwritten medical prescription carefully and explain it in {language}.

RULES:
1. Find EVERY medicine — tablets, capsules, injections, gels, syrups, mouthwashes, anything
2. Convert dosage like 1-0-1 to readable words (morning and night)
3. For diagnosis: if written state it simply; if not written but clinic type visible (dental/eye/skin) mention that; otherwise say not mentioned
4. For each medicine write what it is commonly used for in simple words
5. Write EVERYTHING in {language} except medicine names which stay in English
6. NO notes, NO correction logs, NO disclaimers at end

Output format — exactly this, nothing extra:

[Diagnosis heading in {language}]:
[diagnosis in simple words]

[Medicines heading in {language}]:
1. MedicineName (simple description of what it treats)
   [dose] — [when to take] — [how many days]

2. MedicineName (simple description)
   [dose] — [when to take] — [how many days]"""

    try:
        if image is not None:
            b64 = _image_to_base64(image)
            messages = [
                {"role": "system", "content": system},
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/jpeg;base64,{b64}"}
                        },
                        {
                            "type": "text",
                            "text": task
                        }
                    ]
                }
            ]
            model = "meta-llama/llama-4-scout-17b-16e-instruct"
        else:
            messages = [
                {"role": "system", "content": system},
                {"role": "user",   "content": f"{task}\n\nOCR Text:\n{raw_text}"}
            ]
            model = "llama-3.3-70b-versatile"

        response = client.chat.completions.create(
            model=model,
            messages=messages,
            temperature=0.1,
            max_tokens=2000,
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        err = str(e)
        if language == "Telugu":
            return f"❌ లోపం: {err}"
        elif language == "Hindi":
            return f"❌ त्रुटि: {err}"
        return f"❌ Error: {err}"