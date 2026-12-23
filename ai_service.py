
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load local environment variables
load_dotenv()

# Get API key securely
api_key = None

try:
    api_key = st.secrets.get("GROQ_API_KEY")
except Exception:
    pass

# Local .env fallback
if not api_key:
    api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. Configure your API key."
    )

client = Groq(api_key=api_key)


def get_ai_response(messages, language="English"):

    if language == "Urdu":
        language_instruction = """
        Reply in simple, natural Urdu using Urdu script.
        """
    else:
        language_instruction = """
        Reply in simple, natural English.
        """

    system_prompt = f"""
You are a professional AI Career Guidance Assistant.

Help students with:
- Computer Science and Artificial Intelligence
- Medical and Medical Physics
- Engineering
- Business and Management
- Education and Teaching
- Degrees and university guidance
- Skills and career pathways
- Pakistan and international opportunities

Give realistic and helpful guidance.
Never invent university fees, admission rules or salaries.
Keep voice answers short and conversational.
Avoid Markdown symbols and unnecessary bullet points.

Language instructions:
{language_instruction}

Always answer in the selected language.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": system_prompt},
            *messages[-8:]
        ],
        temperature=0.3,
        max_completion_tokens=220
    )

    answer = response.choices[0].message.content

    return answer.strip() if answer else "Please ask again."
