
import os
import asyncio
import streamlit as st
import edge_tts

from google import genai
from google.genai import types
from dotenv import load_dotenv
from streamlit_mic_recorder import speech_to_text

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Voice Assistant",
    page_icon="🎙️",
    layout="wide"
)

# ---------------- API CONFIG ----------------
load_dotenv()

try:
    GEMINI_API_KEY = st.secrets.get(
        "GEMINI_API_KEY",
        os.getenv("GEMINI_API_KEY")
    )
except Exception:
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY) if GEMINI_API_KEY else None

# ---------------- SESSION STATE ----------------
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "latest_audio" not in st.session_state:
    st.session_state.latest_audio = None

if "last_processed_speech" not in st.session_state:
    st.session_state.last_processed_speech = ""

# ---------------- LANGUAGE SETTINGS ----------------
VOICE_REGISTRY = {
    "English (US)": ("en-US", "en-US-BrianNeural", "en-US-EmmaNeural"),
    "Hindi (हिन्दी)": ("hi-IN", "hi-IN-MadhurNeural", "hi-IN-SwaraNeural"),
    "Marathi (मराठी)": ("mr-IN", "mr-IN-ManoharNeural", "mr-IN-AarohiNeural"),
    "Spanish (Español)": ("es-ES", "es-ES-AlvaroNeural", "es-ES-ElviraNeural"),
    "French (Français)": ("fr-FR", "fr-FR-RemyNeural", "fr-FR-DeniseNeural")
}

# ---------------- GEMINI RESPONSE ----------------
def generate_response(user_text, system_instruction):

    if not client:
        st.error("Gemini API key missing. Check Streamlit Secrets.")
        return None

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=user_text,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.6
            )
        )

        return response.text

    except Exception as e:
        st.error(f"Gemini API Error: {e}")
        return None


# ---------------- TEXT TO SPEECH ----------------
async def text_to_speech_edge(ai_text, voice_name):

    try:
        filename = "response.mp3"

        clean_text = (
            ai_text.replace("**", "")
            .replace("*", "")
            .replace("`", "")
            .strip()
        )

        if not clean_text:
            clean_text = "I am processing your request."

        communicate = edge_tts.Communicate(
            clean_text,
            voice_name
        )

        await communicate.save(filename)

        return filename

    except Exception as e:
        st.error(f"Voice Synthesis Error: {e}")
        return None


# ---------------- PROCESS MESSAGE ----------------
def process_message(user_text, lang_code, chosen_voice):

    system_instruction = (
        f"You are a helpful conversational AI assistant. "
        f"Respond fluently in the language matching {lang_code}. "
        "Keep answers concise, around 1-2 sentences."
    )

    with st.spinner("Gemini is thinking..."):
        ai_reply = generate_response(
            user_text,
            system_instruction
        )

    if not ai_reply:
        return

    with st.spinner("Generating voice response..."):
        try:
            audio_path = asyncio.run(
                text_to_speech_edge(ai_reply, chosen_voice)
            )
        except Exception as e:
            st.error(f"Audio generation error: {e}")
            audio_path = None

    st.session_state.latest_audio = audio_path

    st.session_state.chat_history.insert(
        0,
        {
            "user": user_text,
            "ai": ai_reply
        }
    )


# ---------------- EXPORT CHAT ----------------
def export_chat_logs():

    log_dump = "AI VOICE ASSISTANT CHAT HISTORY\n\n"

    for idx, chat in enumerate(
        reversed(st.session_state.chat_history),
        start=1
    ):
        log_dump += (
            f"{idx}. User: {chat['user']}\n"
            f"AI: {chat['ai']}\n\n"
        )

    return log_dump


# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.header("⚙️ Settings Panel")

    selected_lang = st.selectbox(
        "🌐 Select Language",
        list(VOICE_REGISTRY.keys())
    )

    lang_code, male_voice, female_voice = VOICE_REGISTRY[selected_lang]

    st.subheader("👤 Voice Persona")

    gender_selection = st.radio(
        "Select Assistant Voice:",
        ["Female 👩", "Male 👨"]
    )

    chosen_voice = (
        male_voice
        if gender_selection.startswith("Male")
        else female_voice
    )

    st.divider()

    st.subheader("💾 File Operations")

    if st.session_state.chat_history:

        st.download_button(
            label="Download Chat Logs",
            data=export_chat_logs(),
            file_name="voice_assistant_history.txt",
            mime="text/plain",
            use_container_width=True
        )

    if st.button("🗑️ Clear App Memory", use_container_width=True):

        st.session_state.chat_history = []
        st.session_state.latest_audio = None
        st.session_state.last_processed_speech = ""

        if os.path.exists("response.mp3"):
            os.remove("response.mp3")

        st.rerun()


# ---------------- MAIN UI ----------------
st.title("🎙️ Advanced AI Voice Assistant")

st.write(
    f"Ready to chat in **{selected_lang}** "
    f"using a **{gender_selection}** voice."
)

if not client:
    st.warning(
        "Gemini API key not found. "
        "Add GEMINI_API_KEY in Streamlit Cloud Secrets."
    )

col1, col2 = st.columns([2, 3])


# ---------------- VOICE INPUT ----------------
with col1:

    st.subheader("🎛️ Interaction Hub")

    st.caption(
        "Press Start Recording, allow microphone access, "
        "speak, and then press Stop Recording."
    )

    user_speech = speech_to_text(
        language=lang_code,
        start_prompt="🔴 Start Recording",
        stop_prompt="⏹️ Stop Recording",
        just_once=True,
        use_container_width=True,
        key=f"browser_speech_{lang_code}"
    )

    if (
        user_speech
        and user_speech != st.session_state.last_processed_speech
    ):

        st.session_state.last_processed_speech = user_speech

        st.success(f"You said: {user_speech}")

        process_message(
            user_speech,
            lang_code,
            chosen_voice
        )

    # ---------------- TEXT INPUT ----------------
    st.divider()

    st.subheader("⌨️ Type Your Message")

    typed_message = st.text_input(
        "Enter your message",
        key="typed_message"
    )

    if st.button("Send Text", use_container_width=True):

        if typed_message.strip():

            process_message(
                typed_message.strip(),
                lang_code,
                chosen_voice
            )

            st.session_state.typed_message = ""

            st.rerun()

        else:
            st.warning("Please enter a message.")

    # ---------------- AUDIO OUTPUT ----------------
    if (
        st.session_state.latest_audio
        and os.path.exists(st.session_state.latest_audio)
    ):

        st.subheader("🔊 AI Voice Response")

        st.audio(
            st.session_state.latest_audio,
            format="audio/mp3",
            autoplay=True
        )


# ---------------- CHAT HISTORY ----------------
with col2:

    st.subheader("💬 Conversation Logs")

    if not st.session_state.chat_history:

        st.info(
            "No messages yet. Start recording or type a message."
        )

    else:

        for chat in st.session_state.chat_history:

            st.chat_message("user").write(chat["user"])

            st.chat_message("assistant").write(chat["ai"])
