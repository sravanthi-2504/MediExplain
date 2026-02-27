import streamlit as st
from PIL import Image
from modules.ocr import extract_text
from modules.llm import generate_explanation
from modules.tts import text_to_speech

st.set_page_config(page_title="PharmaLingua AI", layout="centered")

st.title("💊 PharmaLingua AI")
st.write("Upload a prescription and get a simple explanation.")

uploaded_file = st.file_uploader("Upload Prescription", type=["jpg", "jpeg", "png"])

language_map = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te"
}

selected_language = st.selectbox("Select Language", list(language_map.keys()))
lang_code = language_map[selected_language]

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Prescription", use_container_width=True)

    with st.spinner("Understanding prescription..."):
        raw_text = extract_text(image)
        explanation = generate_explanation(raw_text, selected_language)

    st.subheader("Doctor's Instructions (Simplified)")
    st.write(explanation)

    audio_file = text_to_speech(explanation, lang_code)

    st.subheader("Audio Explanation")
    st.audio(audio_file)