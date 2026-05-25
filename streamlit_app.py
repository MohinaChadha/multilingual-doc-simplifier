import streamlit as st
import requests
from datetime import datetime
import os

# Page config
st.set_page_config(
    page_title="Simple Document Helper",
    page_icon="📄",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UX
st.markdown("""
    <style>
    .main {
        padding: 2rem;
    }
    .stButton > button {
        width: 100%;
        padding: 0.75rem;
        font-size: 1.1rem;
    }
    </style>
    """, unsafe_allow_html=True)

# Title and description
st.title("📄 Simple Document Helper")
st.markdown("""
Turn complex documents into simple, easy-to-read versions.

**What it does:**
1. Takes your document (healthcare form, legal notice, benefits letter)
2. Simplifies it to elementary school level
3. Translates to your language
4. You can copy or download the result
""")

st.divider()

# Sidebar for settings
with st.sidebar:
    st.header("⚙️ Settings")
    
    st.subheader("Language")
    language = st.selectbox(
        "What language do you want?",
        ["Hindi", "Marathi", "Spanish"],
        help="We'll translate after simplifying"
    )
    
    st.subheader("Ollama Settings")
    ollama_host = st.text_input(
        "Ollama server URL",
        value="http://localhost:11434",
        help="Default: localhost if running locally"
    )
    
    st.subheader("Translation Settings")
    translate_host = st.text_input(
        "LibreTranslate server URL",
        value="http://localhost:5000",
        help="Default: localhost if running locally"
    )
    
    st.divider()
    st.markdown("""
    ### How to run locally:
    
    **Terminal 1:** Start Ollama
    ```bash
    ollama serve
    ```
    
    **Terminal 2:** Start LibreTranslate
    ```bash
    libretranslate --host 0.0.0.0 --port 5000
    ```
    
    **Terminal 3:** Run this app
    ```bash
    streamlit run streamlit_app.py
    ```
    """)

# Main content area
st.subheader("1️⃣ Paste Your Document")
text_input = st.text_area(
    "Paste the text you want to simplify:",
    height=200,
    placeholder="Paste healthcare forms, legal notices, benefits letters, etc.",
    label_visibility="collapsed"
)

# Language code mapping
language_codes = {
    "Hindi": "hi",
    "Marathi": "mr",
    "Spanish": "es"
}

# Process button
col1, col2, col3 = st.columns([2, 1, 1])

with col1:
    if st.button("🚀 Simplify & Translate", key="process_btn", use_container_width=True):
        if not text_input.strip():
            st.error("❌ Please paste some text first!")
        else:
            with st.spinner("🔄 Processing... This may take 30-60 seconds..."):
                try:
                    # Step 1: Simplify
                    st.info("📚 Simplifying text to elementary level...")
                    
                    simplify_prompt = f"""You are an expert at making complex text simple and easy to understand.

Simplify this text to elementary school level (8-10 year old can understand):
- Use short sentences (max 10 words each)
- Use simple, common words
- Remove jargon and complex terms
- Keep all important information
- Use bullet points if it helps
- Return ONLY the simplified text, no explanations

Text to simplify:
{text_input}"""
                    
                    simplify_response = requests.post(
                        f"{ollama_host}/api/generate",
                        json={
                            "model": "mistral",
                            "prompt": simplify_prompt,
                            "stream": False,
                            "temperature": 0.3
                        },
                        timeout=120
                    )
                    
                    if simplify_response.status_code != 200:
                        st.error(f"❌ Ollama error: {simplify_response.text}")
                        st.stop()
                    
                    simplified_text = simplify_response.json().get("response", "").strip()
                    
                    # Step 2: Translate
                    st.info(f"🌍 Translating to {language}...")
                    
                    translate_response = requests.post(
                        f"{translate_host}/translate",
                        json={
                            "q": simplified_text,
                            "source_language": "en",
                            "target_language": language_codes[language]
                        },
                        timeout=30
                    )
                    
                    if translate_response.status_code != 200:
                        st.error(f"❌ Translation error: {translate_response.text}")
                        st.stop()
                    
                    translated_text = translate_response.json().get("translatedText", "")
                    
                    # Success!
                    st.success("✅ Done!")
                    
                    st.divider()
                    st.subheader(f"📖 Result ({language})")
                    
                    # Display result
                    st.text_area(
                        "Your simplified and translated document:",
                        value=translated_text,
                        height=250,
                        disabled=True,
                        label_visibility="collapsed"
                    )
                    
                    # Download options
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.download_button(
                            label="📥 Download as .txt",
                            data=translated_text,
                            file_name=f"simplified_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    
                    with col2:
                        st.button(
                            "📋 Copy to Clipboard",
                            on_click=lambda: None,  # Streamlit doesn't have native clipboard, users can select/copy
                            use_container_width=True,
                            disabled=True,  # Browser clipboard is tricky, let user select instead
                            help="Click the text area above and use Ctrl+C / Cmd+C"
                        )
                    
                    st.divider()
                    st.subheader("📊 Document Stats")
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Original Length", f"{len(text_input)} chars")
                    with col2:
                        st.metric("Simplified Length", f"{len(simplified_text)} chars")
                    with col3:
                        reduction = round((1 - len(simplified_text) / len(text_input)) * 100)
                        st.metric("Reduction", f"{reduction}%")
                    
                    # Feedback
                    st.divider()
                    st.subheader("💬 Help us improve")
                    feedback = st.radio(
                        "Was this helpful?",
                        ["Yes 👍", "No 👎", "Need improvement"],
                        horizontal=True
                    )
                    if st.button("Send feedback"):
                        st.success("Thank you for your feedback! We'll use this to improve.")
                    
                except requests.exceptions.ConnectionError:
                    st.error(f"""❌ Cannot connect to services!
                    
**Make sure these are running:**
1. Ollama: `ollama serve` (http://localhost:11434)
2. LibreTranslate: `libretranslate --host 0.0.0.0 --port 5000` (http://localhost:5000)
                    """)
                except Exception as e:
                    st.error(f"❌ Error: {str(e)}")

# Footer
st.divider()
st.markdown("""
---
**⚠️ Disclaimer:** This tool is not a substitute for professional medical translation, legal review, or official government services. Always verify critical information with official sources.

**❓ Questions?** Open an issue on GitHub: [multilingual-doc-simplifier](https://github.com/MohinaChadha/multilingual-doc-simplifier)
""")
