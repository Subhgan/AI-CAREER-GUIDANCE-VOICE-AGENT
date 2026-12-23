
import streamlit as st
from streamlit_mic_recorder import speech_to_text
from gtts import gTTS
from io import BytesIO
from ai_service import get_ai_response

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="AI Career Guidance Assistant",
    page_icon="🎓",
    layout="wide"
)

# ---------------- SESSION DATA ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "audio_data" not in st.session_state:
    st.session_state.audio_data = None

if "language" not in st.session_state:
    st.session_state.language = "Urdu"

if "last_voice_text" not in st.session_state:
    st.session_state.last_voice_text = ""

if "error_message" not in st.session_state:
    st.session_state.error_message = ""


# ---------------- AI RESPONSE ----------------

def process_question(question):

    question = question.strip()

    if not question:
        return

    st.session_state.audio_data = None
    st.session_state.error_message = ""

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    try:

        answer = get_ai_response(
            st.session_state.messages,
            st.session_state.language
        )

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        # Generate voice response
        tts_language = (
            "ur" if st.session_state.language == "Urdu"
            else "en"
        )

        audio = BytesIO()

        tts = gTTS(
            text=answer,
            lang=tts_language,
            slow=False
        )

        tts.write_to_fp(audio)
        audio.seek(0)

        st.session_state.audio_data = audio.getvalue()

    except Exception as error:

        st.session_state.error_message = str(error)

        st.session_state.messages.append({
            "role": "assistant",
            "content": "Sorry, connection problem. Please try again."
        })


# ---------------- TEXT SEND CALLBACK ----------------

def send_text_message():

    question = st.session_state.get(
        "typed_question", ""
    ).strip()

    if question:

        # Clear input inside callback
        st.session_state.typed_question = ""

        process_question(question)


# ---------------- DESIGN ----------------

st.markdown("""
<style>

/* Main background */

.stApp {
    background: radial-gradient(
        circle at center,
        #172554 0%,
        #0b1120 65%,
        #030712 100%
    );
    color: #f8fafc;
}

header, footer {
    visibility: hidden;
}

/* Main heading */

.main-title {
    text-align: center;
    color: #67e8f9;
    font-size: 32px;
    font-weight: 800;
    margin-top: 15px;
}

.subtitle {
    text-align: center;
    color: #c4b5fd;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Glowing orb */

.orb {
    width: 135px;
    height: 135px;
    margin: 20px auto 30px auto;
    border-radius: 50%;

    background: radial-gradient(
        circle at 35% 30%,
        #a5f3fc,
        #6366f1 45%,
        #7e22ce 80%,
        #111827
    );

    box-shadow:
        0 0 35px #6366f1,
        0 0 80px #7c3aed;

    animation: pulse 2s infinite alternate;
}

@keyframes pulse {

    from {
        transform: scale(.95);
        box-shadow: 0 0 30px #6366f1;
    }

    to {
        transform: scale(1.06);
        box-shadow: 0 0 80px #a855f7;
    }

}

/* Chat messages */

.stChatMessage {
    background: #172337 !important;
    border: 1px solid #334155 !important;
    border-radius: 14px !important;
    margin-bottom: 12px;
}

.stChatMessage p,
.stChatMessage li,
.stChatMessage div {
    color: #f8fafc !important;
}

/* Welcome box */

.welcome-box {
    background: #172337;
    border: 1px solid #334155;
    border-radius: 15px;
    padding: 22px;
    color: #f8fafc;
    text-align: center;
}

/* Buttons */

.stButton button {
    background: linear-gradient(
        90deg,
        #2563eb,
        #9333ea
    );

    color: white !important;
    border: none;
    border-radius: 10px;
    min-height: 42px;
    font-weight: bold;
}

/* Text input */

.stTextInput input {
    background: #1e293b !important;
    color: white !important;
    border: 1px solid #38bdf8 !important;
    min-height: 42px;
}

/* Audio player */

div[data-testid="stAudio"] {
    background: #172337;
    border-radius: 12px;
    padding: 8px;
}

/* Fixed bottom controls */

.st-key-bottom_bar {
    position: fixed;
    bottom: 0;
    left: 0;
    right: 0;
    z-index: 999;

    background: #111827;
    border-top: 1px solid #334155;

    padding: 12px 22px 15px 22px;
}

/* Language label */

.st-key-bottom_bar [data-testid="stSelectbox"] label {
    color: #67e8f9 !important;
    font-weight: 800 !important;
    font-size: 15px !important;
}

.st-key-bottom_bar [data-testid="stSelectbox"] div {
    color: #ffffff !important;
}

/* Text input label */

.st-key-bottom_bar [data-testid="stTextInput"] label {
    color: #67e8f9 !important;
}

/* Chat bottom spacing */

.stMainBlockContainer {
    padding-bottom: 155px !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("""
<div class="main-title">
🎓 AI CAREER GUIDANCE ASSISTANT
</div>

<div class="subtitle">
Your Personal Voice and Text Career Guide
</div>

<div class="orb"></div>
""", unsafe_allow_html=True)


# ---------------- CHAT AREA ----------------

st.markdown("### 💬 Conversation")

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome-box">

        <h3 style="color:#67e8f9;">
        Welcome to AI Career Guidance!
        </h3>

        <p style="color:#e2e8f0;">
        Ask me about Artificial Intelligence, Computer Science,
        Medical, Engineering, Business and Education.
        </p>

        <p style="color:#a5b4fc;">
        Speak or type your question below.
        </p>

    </div>
    """, unsafe_allow_html=True)

else:

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.write(message["content"])


# ---------------- ERROR DISPLAY ----------------

if st.session_state.error_message:

    st.error(st.session_state.error_message)


# ---------------- AI AUDIO ----------------

if st.session_state.audio_data:

    st.markdown("### 🔊 AI Voice Response")

    st.audio(
        st.session_state.audio_data,
        format="audio/mp3",
        autoplay=True
    )


# ---------------- FIXED BOTTOM BAR ----------------

with st.container(key="bottom_bar"):

    col_language, col_mic, col_text, col_send = st.columns(
        [1.35, 1.15, 5, 1.2],
        vertical_alignment="center"
    )

    # Language selector

    with col_language:

        language = st.selectbox(
            "🌐 Language",
            ["Urdu", "English"],
            index=(
                0 if st.session_state.language == "Urdu"
                else 1
            ),
            key="language_choice"
        )

        st.session_state.language = language

    # Microphone

    with col_mic:

        speech_language = (
            "ur-PK" if language == "Urdu"
            else "en-US"
        )

        voice_text = speech_to_text(
            language=speech_language,
            start_prompt="🎙️ Speak",
            stop_prompt="⏹️ Stop",
            just_once=True,
            key="career_mic"
        )

    # Text input with Enter support

    with col_text:

        st.text_input(
            "Message",
            placeholder="Type your question and press Enter...",
            key="typed_question",
            label_visibility="collapsed",
            on_change=send_text_message
        )

    # Send button

    with col_send:

        st.button(
            "➤ SEND",
            key="send_message",
            use_container_width=True,
            on_click=send_text_message
        )


# ---------------- VOICE PROCESSING ----------------

if voice_text and voice_text != st.session_state.last_voice_text:

    st.session_state.last_voice_text = voice_text

    process_question(voice_text)

    st.rerun()
