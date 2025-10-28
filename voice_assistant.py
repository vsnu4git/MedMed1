import streamlit as st
import tempfile
import os
import base64
from openai import OpenAI
from config import client

def doctor_realtime_voice():
    st.subheader("🎙️ Real-Time Doctor Voice Assistant") 

    audio_file = st.audio_input("Talk to Doctor AI in real time")

    if audio_file is not None:
        audio_bytes = audio_file.getvalue()

        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as temp_audio:
            temp_audio.write(audio_bytes)
            temp_audio_path = temp_audio.name

        st.success("✅ Audio received. Processing your question...")

        transcription = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",
            file=open(temp_audio_path, "rb")
        )

        query_text = transcription.text
        st.write(f"🗣️ You said: {query_text}")

        # Get text answer
        response = client.responses.create(
            model="gpt-4o-mini",
            input=f"You are an AI doctor. Respond concisely to: {query_text}"
        )

        reply_text = response.output_text

        # Generate voice reply
        tts = client.audio.speech.create(
            model="gpt-4o-mini-tts",
            voice="alloy",
            input=reply_text
        )

        reply_audio_path = "doctor_reply.mp3"
        tts.stream_to_file(reply_audio_path)

        st.audio(reply_audio_path)
        st.info("👩‍⚕️ Doctor AI has replied.")

        os.remove(temp_audio_path)


def transcribe_audio(audio_path: str):
    """Transcribe audio file into text."""
    print(f"🗣️ Transcribing {audio_path} ...")
    from openai import OpenAI
    import os

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    with open(audio_path, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="gpt-4o-mini-transcribe",
            file=audio_file
        )
    return transcript.text


def ask_doctor(query: str):
    """Ask AI Doctor a question and get concise response."""
    print(f"💬 Doctor AI answering: {query}")
    from openai import OpenAI
    import os

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    response = client.responses.create(
        model="gpt-4o-mini",
        input=f"You are a professional medical AI. {query}",
        max_output_tokens=400
    )
    return response.output_text
