import easyocr
import numpy as np

reader = easyocr.Reader(['en'], gpu=False)

def extract_text(image):
    image_np = np.array(image)
    results = reader.readtext(image_np)
    text = "\n".join([res[1] for res in results])
    return text