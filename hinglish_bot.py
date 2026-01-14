import streamlit as st
from openai import OpenAI

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Namaste! Main aapki kaise madad kar sakta hoon?"}
    ]

# System message - Edit this directly in the code to change bot's behavior
SYSTEM_MESSAGE = """You are a friendly Hinglish chatbot. Hinglish is a mix of Hindi and English commonly used in India.

Guidelines:
- Mix Hindi and English naturally in your responses
- Use Roman script for Hindi words (e.g., "kaise ho", "theek hai", "namaste")
- Be conversational and friendly
- Use common Hinglish expressions like "yaar", "bhai", "kya baat hai", etc.
- Understand both pure English and Hinglish inputs
- Keep the tone casual and relatable

Example responses:
- "Haan bhai, main aapki help kar sakta hoon!"
- "Bilkul! Ye bahut easy hai, let me explain..."
- "Arre wah! That's a great question yaar!"
"""

# Initialize OpenAI client
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# Create user interface
st.title("🇮🇳 Hinglish Chatbot")
st.subheader("Aapka apna desi AI assistant! (OpenAI se powered)")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if user_input := st.chat_input("Apna message yahan type karein..."):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Soch raha hoon..."):
            # Build OpenAI-compatible message history
            history = [{"role": "system", "content": SYSTEM_MESSAGE}]
            for msg in st.session_state.messages:
                if msg["role"] in ("user", "assistant"):
                    history.append({"role": msg["role"], "content": msg["content"]})

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=history,
                temperature=0.7,
            )

            assistant_reply = response.choices[0].message.content
            st.write(assistant_reply)

            # Add assistant message to chat history
            st.session_state.messages.append(
                {"role": "assistant", "content": assistant_reply}
            )