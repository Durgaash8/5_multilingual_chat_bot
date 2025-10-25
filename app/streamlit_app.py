import streamlit as st
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))



# Initialize chatbot

from src.chatbot import MultilingualChatbot

# get absolute path to intents.json (adjust path if needed)
intents_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "intents.json"))

chatbot = MultilingualChatbot(intents_path)

# Streamlit UI
st.set_page_config(page_title="Multilingual Chatbot", page_icon="('.')", layout="centered")

st.title("Multilingual Chatbot")
st.write("This chatbot can understand and respond in multiple languages (English, Hindi, Spanish, French).")

# Chat input
user_input = st.text_input("You:", "")

if user_input:
    response = chatbot.get_response(user_input)
    st.text_area("Bot:", value=response, height=100)
