# app.py — MediExplain AI
# Run: streamlit run app.py
# pip install streamlit pillow groq python-dotenv

import streamlit as st
from PIL import Image
from modules.llm import generate_explanation
from modules.tts import text_to_speech

st.set_page_config(page_title="MediExplain AI", page_icon="🩺", layout="centered")

st.markdown("""
<style>
    [data-testid="stSidebar"]        { display: none !important; }
    [data-testid="collapsedControl"] { display: none !important; }
    #MainMenu { display: none !important; }
    header    { display: none !important; }
    footer    { display: none !important; }
    .block-container { padding-top: 2rem; max-width: 750px; }
    .title-box {
        background: linear-gradient(135deg, #2dada8, #1a8f8b);
        padding: 28px 32px; border-radius: 18px;
        margin-bottom: 28px; color: white;
    }
    .title-box h1 { margin: 0; font-size: 2rem; }
    .title-box p  { margin: 8px 0 0; opacity: 0.88; font-size: 1rem; }
    .step-badge {
        background: #e6f7f6; color: #2dada8; padding: 5px 16px;
        border-radius: 20px; font-size: 0.82rem; font-weight: 700;
        display: inline-block; margin-bottom: 14px; border: 1px solid #b2e8e6;
    }
    .result-card {
        background: white; border-radius: 16px; padding: 28px 32px;
        margin-top: 8px; box-shadow: 0 3px 16px rgba(45,173,168,0.10);
        border-top: 4px solid #2dada8; font-size: 1.08rem;
        line-height: 2; color: #2c3e3d; white-space: pre-wrap;
    }
    .empty-state { text-align: center; padding: 70px 20px; color: #6b8585; }
    .empty-state h3 { color: #1a2e2d; margin-bottom: 8px; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="title-box">
    <h1>🩺 MediExplain AI</h1>
    <p>Upload your prescription — get a simple explanation in your language.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="step-badge">🌐 Step 1 — Choose Language</div>', unsafe_allow_html=True)
language_map = {"English": "en", "Hindi": "hi", "Telugu": "te"}
selected_language = st.radio(
    "lang", options=list(language_map.keys()),
    horizontal=True, label_visibility="collapsed"
)
lang_code = language_map[selected_language]

st.markdown("<br>", unsafe_allow_html=True)
st.markdown('<div class="step-badge">📤 Step 2 — Upload Prescription</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Upload", type=["jpg", "jpeg", "png"], label_visibility="collapsed"
)

if uploaded_file:
    image = Image.open(uploaded_file)
    st.image(image, caption="Your prescription", use_container_width=True)

    with st.spinner("Reading prescription and generating explanation..."):
        # Pass image directly to vision LLM — no OCR step needed
        explanation = generate_explanation(
            raw_text="",
            language=selected_language,
            image=image
        )

    st.markdown('<div class="step-badge">📋 Your Results</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="result-card">{explanation}</div>', unsafe_allow_html=True)

    st.markdown('<div class="step-badge" style="margin-top:20px">🔊 Audio</div>', unsafe_allow_html=True)
    with st.spinner("Generating audio..."):
        audio_file = text_to_speech(explanation, lang_code)
    st.audio(audio_file)

else:
    st.markdown("""
    <div class="empty-state">
        <div style="font-size:3.5rem;margin-bottom:16px">📋</div>
        <h3>Upload a prescription to get started</h3>
        <p>Works with handwritten and printed prescriptions.</p>
    </div>
    """, unsafe_allow_html=True)