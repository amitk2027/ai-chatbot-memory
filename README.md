# 🤖 AI Chatbot with Conversational Memory Using LangChain

Minor Project | AI/ML Internship | Amit Kalaliya | Roll No: AIML-A6/May-9912 | Batch: May 2026

## What this project does

A simple chatbot that remembers previous messages in the same conversation. Most basic chatbots forget what was said before — this one doesn't, because it uses LangChain's memory feature.

## Tech Stack

- Python
- LangChain
- Streamlit
- Groq API (free LLM access)

## Project Structure

```
project1_chatbot/
├── app.py              # Main chatbot code
├── requirements.txt    # Python packages needed
├── setup.bat           # Double-click for first-time automatic setup
├── run.bat             # Double-click to run the app after setup
└── README.md           # This file
```

## Easiest Way to Run (Recommended)

Just double-click **`setup.bat`** inside this folder. It will automatically:
- Check for Python 3.11 (and tell you where to get it if missing)
- Create a virtual environment
- Install all required packages
- Launch the app

After the first time, you can just double-click **`run.bat`** to start the app again (faster, since it skips reinstalling packages).

Note: This uses Python 3.11 specifically, even if you have a newer version like 3.14 installed. Some packages (like numpy) don't yet have ready-made installers for the newest Python versions, which causes install errors. Python 3.11 avoids this completely.

---

## Manual Setup (if you prefer doing it yourself)

### 1. Get a free Groq API key
Go to https://console.groq.com, sign up for free, and create an API key.

### 2. Open a terminal in this folder
Make sure you're inside the `project1_chatbot` folder before running any commands.

### 3. (Recommended) Create a virtual environment
```
python -m venv venv
venv\Scripts\activate        (Windows)
source venv/bin/activate     (Mac/Linux)
```

### 4. Install the required packages
```
pip install -r requirements.txt
```

### 5. Run the app
```
streamlit run app.py
```

### 6. Use it
- Paste your Groq API key in the box at the top
- Start chatting
- Tell it something (like your name) and ask about it a few messages later — it will remember

## How memory works

LangChain's `ConversationBufferMemory` stores every message from the conversation. Each time you send a new message, the full history is sent along with it to the AI model, so the model has the context of everything said before.

## GitHub Setup

```
git init
git add .
git commit -m "Initial commit - AI chatbot with memory"
git remote add origin https://github.com/YOUR_USERNAME/ai-chatbot-langchain.git
git push -u origin main
```

⚠️ Do not upload your API key to GitHub. Only paste it directly into the app when running it locally.

## References

- LangChain Docs: https://python.langchain.com
- Groq API Docs: https://console.groq.com/docs
- Streamlit Docs: https://docs.streamlit.io
