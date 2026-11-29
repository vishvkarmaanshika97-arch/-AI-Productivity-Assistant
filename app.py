
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(
    page_title="AI Productivity Assistant",
    page_icon="✨",
    layout="centered"
)

st.title("✨ AI Productivity Assistant")
st.write("Your AI-powered productivity and study companion.")

# Get Gemini API key securely
try:
    api_key = st.secrets.get("GEMINI_API_KEY", "")
except Exception:
    api_key = ""

api_key = api_key or os.getenv("GEMINI_API_KEY", "")

if not api_key:
    st.warning(
        "Gemini API key is not configured. "
        "Please add GEMINI_API_KEY in Streamlit Secrets."
    )
    st.stop()

client = genai.Client(api_key=api_key)

# Select productivity tool
feature = st.selectbox(
    "Choose a tool",
    [
        "Text Summarizer",
        "Hindi-English Translator",
        "Quiz Generator",
        "Email Writer",
        "Study Notes Generator",
        "Resume Reviewer"
    ]
)

# Feature-specific options
if feature == "Hindi-English Translator":
    target_language = st.selectbox(
        "Translate into",
        ["Hindi", "English"]
    )

elif feature == "Quiz Generator":
    question_count = st.slider(
        "Number of questions",
        min_value=5,
        max_value=20,
        value=10
    )

elif feature == "Email Writer":
    email_tone = st.selectbox(
        "Email tone",
        ["Professional", "Friendly", "Formal"]
    )

elif feature == "Study Notes Generator":
    note_level = st.selectbox(
        "Notes level",
        ["Beginner", "College level", "Detailed"]
    )

# Input text
user_text = st.text_area(
    "Enter your text or topic",
    height=200,
    placeholder="Type or paste your text here..."
)

# Generate response
if st.button("✨ Generate", type="primary"):

    if not user_text.strip():
        st.warning("Please enter some text or a topic first.")

    else:
        if feature == "Text Summarizer":
            prompt = (
                "Summarize the following text in clear, simple language. "
                "Keep the important points and use bullet points when useful.\n\n"
                + user_text
            )

        elif feature == "Hindi-English Translator":
            prompt = (
                f"Translate the following text into {target_language}. "
                "Keep the meaning accurate and natural.\n\n"
                + user_text
            )

        elif feature == "Quiz Generator":
            prompt = (
                f"Create {question_count} educational quiz questions "
                "from the following content. Include multiple-choice "
                "options and an answer key at the end.\n\n"
                + user_text
            )

        elif feature == "Email Writer":
            prompt = (
                f"Write a clear and professional email in a "
                f"{email_tone.lower()} tone based on these details. "
                "Include a suitable subject line.\n\n"
                + user_text
            )

        elif feature == "Study Notes Generator":
            prompt = (
                f"Create well-organized study notes at {note_level.lower()} "
                "level. Use headings, definitions, important points "
                "and examples where useful.\n\n"
                + user_text
            )

        else:
            prompt = (
                "Review the following resume text. Give constructive "
                "suggestions about skills, clarity, structure and "
                "professional wording. Do not invent qualifications "
                "or experience.\n\n"
                + user_text
            )

        try:
            with st.spinner("AI is generating your result..."):

                response = client.models.generate_content(
                    model="gemini-3.1-flash-lite",
                    contents=prompt
                )

            result = response.text

            if result:
                st.subheader("Generated Result")
                st.write(result)

                st.download_button(
                    label="Download Result",
                    data=result,
                    file_name="AI_Productivity_Result.txt",
                    mime="text/plain"
                )
            else:
                st.error("The AI returned an empty response.")

        except Exception as e:
            st.error("Could not generate the response.")
            st.info(
                "Please check your API key, model access, "
                "internet connection and API quota."
            )
            st.caption(str(e))
              
