import streamlit as st
import os
from crew_logic import create_summary_crew

# Page Config
st.set_page_config(page_title="AI Text Summarizer", page_icon="📝", layout="centered")

# Custom CSS for a premium look
st.markdown("""
    <style>
    .main {
        background-color: #f8f9fa;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007bff;
        color: white;
        font-weight: bold;
    }
    .stTextArea>div>div>textarea {
        border-radius: 10px;
    }
    .summary-box {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #007bff;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    </style>
    """, unsafe_allow_html=True)

st.title("📝 AI Text Summarizer")
st.markdown("Enter any text below and let the CrewAI agents summarize it for you.")

# Input Area
text_input = st.text_area("Content to Summarize", height=250, placeholder="Paste your text here...")

# Summarize Button
if st.button("Summarize"):
    if not text_input.strip():
        st.warning("Please enter some text to summarize.")
    else:
        # Check for API Key (we will set this in .env later as per user request)
        if not os.getenv("GEMINI_API_KEY"):
            st.error("Gemini API Key is missing. Please set it in the `.env` file.")
        else:
            with st.spinner("CrewAI is working on your summary..."):
                try:
                    crew = create_summary_crew(text_input)
                    result = crew.kickoff()
                    
                    st.success("Summary Generated!")
                    st.markdown("### 📋 Result")
                    st.markdown(f'<div class="summary-box">{result}</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.error(f"An error occurred: {e}")

# Footer
st.markdown("---")
st.markdown("Built with Streamlit & CrewAI")