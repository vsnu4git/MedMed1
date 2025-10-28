import streamlit as st
from voice_assistant import doctor_realtime_voice
from tablet_scanner import identify_tablet
from prescription_scanner import process_prescription
from config import client

st.set_page_config(page_title="💊 MedCare Agent", page_icon="💊", layout="wide")

# App title
st.title("💊 MedCare Agent")
st.markdown("Your intelligent AI medical companion — all-in-one doctor, scanner, and assistant.")

# Tabs (Deep Research removed)
tab1, tab2, tab3, tab4 = st.tabs([
    "🩺 Doctor Chatbot", 
    "🎙️ Voice Assistant", 
    "📷 Prescription Scanner", 
    "💊 Tablet Scanner"
])

# 🩺 1. Doctor Chatbot
with tab1:
    st.subheader("Chat with Doctor AI")
    user_input = st.text_input("Ask your question here:")
    
    if st.button("Send", key="chat"):
        if user_input.strip():
            with st.spinner("Doctor is thinking..."):
                reply = client.responses.create(
                    model="gpt-4o-mini",
                    input=f"You are a helpful and knowledgeable medical assistant. {user_input}",
                    max_output_tokens=400
                )
            st.success(reply.output_text)
        else:
            st.warning("Please enter a question before sending.")

# 🎙️ 2. Voice Assistant
with tab2:
    st.subheader("Talk to Doctor AI (Realtime)")
    st.info("Click below to start voice conversation with the AI doctor.")
    doctor_realtime_voice()

# 📷 3. Prescription Scanner
with tab3:
    st.subheader("Upload a Prescription")
    image_file = st.file_uploader("Upload prescription image", type=["jpg", "jpeg", "png"])
    
    if st.button("Scan Prescription"):
        if image_file:
            with open("prescription.jpg", "wb") as f:
                f.write(image_file.read())
            process_prescription("prescription.jpg")
        else:
            st.warning("Please upload a valid prescription image first.")

# 💊 4. Tablet Scanner
with tab4:
    st.subheader("Upload a Tablet Image")
    tab_image = st.file_uploader("Upload tablet image", type=["jpg", "jpeg", "png"])
    
    if st.button("Identify Tablet"):
        if tab_image:
            with open("tablet.jpg", "wb") as f:
                f.write(tab_image.read())
            info = identify_tablet("tablet.jpg")
            st.json(info)
        else:
            st.warning("Please upload a tablet image first.")
