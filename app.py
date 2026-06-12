import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import base64
from streamlit_mic_recorder import speech_to_text

# 1. Page Config for Responsive Layout
st.set_page_config(
    page_title="AI Language Translator",
    page_icon="🌐",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. Session State Setup
if "input_text" not in st.session_state:
    st.session_state.input_text = ""

# Function to load local image as background
def get_base64_of_bin_file(bin_file):
    with open(bin_file, 'rb') as f:
        data = f.read()
    return base64.b64encode(data).decode()

# Background Image Configuration
img_file = "istockphoto-1881648583-612x612.jpg"

try:
    img_base64 = get_base64_of_bin_file(img_file)
    bg_css = f"""
    <style>
        .stApp {{
            background-image: url("data:image/jpeg;base64,{img_base64}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        
        /* White Card Layout for Responsiveness */
        .block-container {{
            background: #ffffff !important;
            padding: 2.5rem !important;
            border-radius: 15px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.6); 
            margin-top: 3rem;
            margin-bottom: 3rem;
            max-width: 800px;
        }}
        
        .block-container label, .block-container p, .block-container span, .block-container h1, .block-container h3 {{
            color: #000000 !important;
        }}
        
        div.stButton > button:first-child p, div.stButton > button:first-child span {{
            color: #ffffff !important;
        }}
        
        .stTextArea textarea, div[data-baseweb="select"] > div {{
            background-color: #f8f9fa !important;
            color: #000000 !important;
            border: 2px solid #cbd5e0 !important;
            border-radius: 8px !important;
        }}
        
        div[data-testid="stCodeBlock"] > div, pre {{
            background-color: #f8f9fa !important;
            border-radius: 8px !important;
        }}
        pre code, pre code span {{
            color: #000000 !important;
            font-size: 16px !important;
        }}
        
        .main-title {{
            text-align: center;
            color: #000000 !important;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            font-weight: 800;
            padding-bottom: 15px;
            font-size: 2.5rem;
        }}
        
        .translate-btn button {{
            background: linear-gradient(135deg, #2b5876, #4e4376) !important;
            border: none !important;
            padding: 10px 20px !important;
            border-radius: 8px !important;
            width: 100% !important;
        }}
    </style>
    """
    st.markdown(bg_css, unsafe_allow_html=True)
except FileNotFoundError:
    st.warning("Background image not found. App will run without it.")

# App Title
st.markdown("<h1 class='main-title'>🌐 AI Language Translator</h1>", unsafe_allow_html=True)

languages = {
    "en": "English 🇬🇧", "mr": "Marathi 🇮🇳", "hi": "Hindi 🇮🇳",
    "fr": "French 🇫🇷", "es": "Spanish 🇪🇸", "de": "German 🇩🇪",
    "ja": "Japanese 🇯🇵", "ar": "Arabic 🇦🇪", "ru": "Russian 🇷🇺",
    "zh-CN": "Chinese 🇨🇳"
}

english_accents = {
    "com": "Default (US)",
    "co.uk": "British English",
    "com.au": "Australian English",
    "co.in": "Indian English"
}

# --- Frontend Audio Recorder Component ---
st.markdown("<p style='font-weight:bold; color:black;'>🎙️ Speak to Translate (Click & Speak):</p>", unsafe_allow_html=True)
spoken_text = speech_to_text(language='en', use_container_width=True, just_once=True, key='STT')

if spoken_text:
    st.session_state.input_text = spoken_text

# Text Input Area
text_to_translate = st.text_area("✍️ Enter text to translate:", value=st.session_state.input_text, height=120)

# Dropdown Columns
col1, col2, col3 = st.columns(3)
with col1:
    source_lang = st.selectbox("📤 Source", list(languages.keys()), format_func=lambda x: languages[x])
with col2:
    target_lang = st.selectbox("📥 Target", list(languages.keys()), index=1, format_func=lambda x: languages[x]) 
with col3:
    accent = st.selectbox("🗣️ Voice Accent (English Only)", list(english_accents.keys()), format_func=lambda x: english_accents[x])

st.write("") 

# Execution Button
st.markdown("<div class='translate-btn'>", unsafe_allow_html=True)
if st.button("✨ Translate Now"):
    if text_to_translate.strip():
        with st.spinner("Processing translation..."):
            try:
                # Using the new deep-translator library
                translated_text = GoogleTranslator(source=source_lang, target=target_lang).translate(text_to_translate)
                
                st.markdown("<h3 style='color: #000000; margin-top:20px; font-weight: bold;'>🎉 Translation Result:</h3>", unsafe_allow_html=True)
                st.code(translated_text, language="")
                
                # TTS Audio Output
                try:
                    if target_lang == "en":
                        tts = gTTS(text=translated_text, lang=target_lang, tld=accent)
                    else:
                        tts = gTTS(text=translated_text, lang=target_lang)
                        
                    audio_file = "translation_audio.mp3"
                    tts.save(audio_file)
                    st.markdown("<p style='color: #000000; font-weight: bold; margin-top: 15px;'>🔊 Listen:</p>", unsafe_allow_html=True)
                    st.audio(audio_file, format="audio/mp3")
                except Exception:
                    st.info("Audio format is not supported for this language.")
                    
            except Exception as e:
                st.error(f"Network Error: Unable to reach translation services. ({e})")
    else:
        st.warning("Please enter some text before translating.")
st.markdown("</div>", unsafe_allow_html=True)