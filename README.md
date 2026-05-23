# 🚀 LangChain Chatbot with Groq

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![LangChain](https://img.shields.io/badge/LangChain-LCEL-purple)
![Groq](https://img.shields.io/badge/Groq-Ultra--Fast-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-UI-red)
![HuggingFace](https://img.shields.io/badge/HuggingFace-Live%20Demo-yellow)

A streaming AI chatbot built with **LangChain LCEL**, **Groq**, and **Streamlit**. Switch between personas, write custom system prompts, and control creativity — all in real time.

🔗 **Live Demo:** [huggingface.co/spaces/MotavalD/LangChain-Groq-Chatbot](https://huggingface.co/spaces/MotavalD/LangChain-Groq-Chatbot)

---

## Features

- 🎭 **4 built-in personas** — Helpful Assistant, Code Reviewer, Interview Coach, Explain Like I'm 5
- ✍️ **Custom system prompt** — write your own AI instructions from scratch
- 🎨 **Temperature control** — slide from focused/factual to creative/random
- 💬 **Chat history** — model remembers the last 10 messages for context
- ⚡ **Real-time streaming** — token-by-token output like ChatGPT
- 🔄 **Model switching** — LLaMA 3.1 8B, LLaMA 3.3 70B, Mixtral 8x7B

---

## Tech stack

| Layer | Tool |
|---|---|
| LLM framework | LangChain (LCEL) |
| LLM provider | Groq (LLaMA 3.1 / Mixtral) |
| UI | Streamlit |
| Output parsing | StrOutputParser |
| Prompt management | ChatPromptTemplate |

---

## Run locally

```bash
git clone https://github.com/dhruv-motaval/langchain-groq-chatbot
cd langchain-groq-chatbot

pip install -r requirements.txt

streamlit run app.py
```

Get your free Groq API key at [console.groq.com](https://console.groq.com)

---

## Project structure

```
langchain-groq-chatbot/
│
├── app.py               # Main Streamlit app
├── requirements.txt     # Dependencies
└── README.md
```

---

## Key concepts implemented

- **LCEL pipeline** — `prompt | llm | StrOutputParser()` chain
- **Provider agnostic** — swap Groq for OpenAI/Claude in one line
- **Streaming** — `chain.stream()` for real-time token output
- **Sliding window memory** — last 10 messages sent as history to avoid token limit
- **`@st.cache_resource`** — chain loaded once, not rebuilt on every Streamlit rerun
- **Dynamic system prompts** — persona changes the AI behaviour without touching the chain

---

## Personas

| Persona | Best for |
|---|---|
| 🤖 Helpful Assistant | General questions |
| 💻 Code Reviewer | Paste code and get feedback |
| 🎓 Interview Coach | Practice tech interviews |
| 🧠 Explain Like I'm 5 | Understanding complex topics simply |
| ✍️ Custom | Build your own AI personality |

---

*Built by [Dhruv Motaval](https://www.linkedin.com/in/dhruv-motaval/) — B.Tech AI, Parul University*
