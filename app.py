# AI Chatbot with Memory - Minor Project
# Name: Amit Kalaliya | Roll No: AIML-A6/May-9912 | Batch: May 2026
# This chatbot remembers what you said earlier in the same conversation.

import streamlit as st
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain
from langchain_groq import ChatGroq

st.title("🤖 AI Chatbot with Memory")
st.write("This chatbot remembers our past messages during this session.")

# ask for groq api key
api_key = st.text_input("Enter your Groq API Key:", type="password")
st.caption("Get a free key at https://console.groq.com")

# memory keeps track of the full conversation for the LLM
if "memory" not in st.session_state:
    st.session_state.memory = ConversationBufferMemory()

# chat_history is just for showing messages on screen
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# show old messages
for role, text in st.session_state.chat_history:
    st.chat_message(role).write(text)

# get new message from user
user_input = st.chat_input("Type your message here...")

if user_input:
    if not api_key:
        st.warning("Please enter your Groq API key first.")
        st.stop()

    # show and save user's message
    st.chat_message("user").write(user_input)
    st.session_state.chat_history.append(("user", user_input))

    # connect to groq llm
    llm = ChatGroq(api_key=api_key, model_name="llama-3.1-8b-instant")

    # ConversationChain uses memory to remember past messages
    chain = ConversationChain(llm=llm, memory=st.session_state.memory)

    # get reply and show it
    reply = chain.predict(input=user_input)
    st.chat_message("assistant").write(reply)
    st.session_state.chat_history.append(("assistant", reply))

# button to clear memory and start fresh
if st.button("Clear Chat"):
    st.session_state.chat_history = []
    st.session_state.memory = ConversationBufferMemory()
    st.rerun()
