import streamlit as st
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.chatbot import MultilingualChatbot

# Initialize chatbot
chatbot = MultilingualChatbot()

# Streamlit UI
st.set_page_config(page_title="Multilingual Chatbot", page_icon="('.')", layout="centered")

st.title("Multilingual Chatbot")
st.write("This chatbot can understand and respond in multiple languages (English, Hindi, Spanish, French).")

# Chat input
user_input = st.text_input("You:", "")

if user_input:
    response = chatbot.get_response(user_input)
    st.text_area("Bot:", value=response, height=100)
