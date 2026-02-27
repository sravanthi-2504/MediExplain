# modules/ocr.py
# OCR is no longer used — vision LLM reads image directly
# Kept for compatibility in case other team members import it

from PIL import Image

def extract_text(image) -> str:
    """
    This function is kept for backward compatibility.
    The app now passes images directly to the vision LLM in llm.py.
    """
    return ""