import streamlit as st
from openai import OpenAI

# Initialize session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "How can I help you today?"}
    ]

# Initialize OpenAI client (uses OpenAI API directly)
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

SYSTEM_MESSAGE = "You are a helpful AI assistant. Have a natural conversation with the user."

# Create user interface
st.title("🗣️ Conversational Chatbot")
st.subheader("Simple Chat Interface using OpenAI")

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if user_input := st.chat_input("Your question"):
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Generate assistant response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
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