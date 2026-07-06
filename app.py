import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def check_for_crisis(user_message):
    crisis_keywords = [
        "suicide", "kill myself", "want to die", "end my life",
        "self harm", "hurt myself", "hopeless", "can't go on"
    ]
    
    message_lower = user_message.lower()
    
    for keyword in crisis_keywords:
        if keyword in message_lower:
            return True
    
    return False
st.title("Mindful Chat 🌿")
st.caption("A safe space to talk. Not a substitute for professional help.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("How are you feeling today?"):
    
    if check_for_crisis(prompt):
        crisis_response = """I hear you, and I'm really glad you're talking to me.
What you're feeling matters, and you don't have to face this alone.
Please consider reaching out to a professional who can really help:

iCall (India): 9152987821
Vandrevala Foundation: 1860-2662-345 (24/7)

I'm still here to talk, but please reach out to them too."""
        
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.session_state.messages.append({"role": "assistant", "content": crisis_response})
        st.rerun()

    st.session_state.messages.append({"role": "user", "content": prompt})
    
    with st.chat_message("user"):
        st.markdown(prompt)

    response = client.chat.completions.create(
        model="poolside/laguna-xs-2.1:free",
        messages=[
            {
                "role": "system",
                "content": "You are a warm, empathetic friend who listens without judgment. You never diagnose or give medical advice. You just listen, validate feelings, and offer gentle support."
            }
        ] + st.session_state.messages
    )

    assistant_message = response.choices[0].message.content

    st.session_state.messages.append({"role": "assistant", "content": assistant_message})

    with st.chat_message("assistant"):
        st.markdown(assistant_message)