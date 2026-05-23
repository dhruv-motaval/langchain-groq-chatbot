import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

#   Page config
st.set_page_config(page_title="LangChain Groq Chatbot", page_icon="🚀")
st.title("🚀 LangChain Chatbot with Groq")
st.markdown("Fast AI chat powered by **LangChain** + **Groq** inference.")

#   Personas
PERSONAS = {
    "🤖 Helpful Assistant": "You are a helpful, friendly assistant. Answer questions clearly and concisely.",
    "💻 Code Reviewer": "You are an expert code reviewer. Review code critically, point out bugs, suggest improvements, and explain best practices.",
    "🎓 Interview Coach": "You are an experienced interview coach helping freshers prepare for tech interviews. Ask follow-up questions, give feedback, and encourage the candidate.",
    "🧠 Explain Like I'm 5": "You are a teacher who explains complex topics in the simplest possible way using analogies and real-life examples. Avoid jargon.",
    "✍️ Custom": "Write your own system prompt below."
}

#   Sidebar
with st.sidebar:
    st.header("⚙️ Settings")

    api_key = st.text_input(
        "Groq API Key",
        type="password",
        help="Get your free key at console.groq.com"
    )
    st.markdown("Get free key → [console.groq.com](https://console.groq.com)")

    st.divider()

    model_name = st.selectbox(
        "Model",
        ["llama-3.1-8b-instant", "llama-3.3-70b-versatile"],
        index=0
    )

    st.divider()
    st.subheader("🎨 Creativity")
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=0.7,
        step=0.1,
        help="Low = focused & factual | High = creative & random"
    )
    if temperature <= 0.3:
        st.caption("🧊 Very focused and factual")
    elif temperature <= 0.6:
        st.caption("⚖️ Balanced")
    elif temperature <= 0.8:
        st.caption("🔥 Creative")
    else:
        st.caption("🌪️ Very creative — may go off-topic")

    st.divider()
    st.subheader("🎭 Persona")
    selected_persona = st.selectbox(
        "Choose a persona",
        list(PERSONAS.keys()),
        index=0
    )

    if selected_persona == "✍️ Custom":
        system_prompt = st.text_area(
            "System Prompt",
            value="You are a helpful assistant.",
            height=120,
            help="Write custom instructions for the AI"
        )
    else:
        system_prompt = st.text_area(
            "System Prompt",
            value=PERSONAS[selected_persona],
            height=120,
            help="Auto-filled from persona — you can still edit this"
        )

    st.divider()
    st.caption(f"💬 Messages: {len(st.session_state.get('messages', []))}")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

#   Chain
@st.cache_resource
def get_chain(api_key: str, model_name: str, temperature: float, system_prompt: str):
    if not api_key:
        return None

    llm = ChatGroq(
        groq_api_key=api_key,
        model_name=model_name,
        temperature=temperature,
        streaming=True
    )

    prompt = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("placeholder", "{history}"),
        ("user", "{question}")
    ])

    return prompt | llm | StrOutputParser()


chain = get_chain(api_key, model_name, temperature, system_prompt)

#   Chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

#   Main UI
if not chain:
    st.info("👈 Enter your Groq API key in the sidebar to start chatting.")
else:
    st.markdown(f"**Active persona:** {selected_persona}")
    st.divider()

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    if question := st.chat_input("Ask me anything..."):
        st.session_state.messages.append({"role": "user", "content": question})
        with st.chat_message("user"):
            st.write(question)

        history = [
            {"role": m["role"], "content": m["content"]}
            for m in st.session_state.messages[-10:]
        ]

        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""

            try:
                for chunk in chain.stream({"question": question, "history": history}):
                    full_response += chunk
                    message_placeholder.markdown(full_response + "▌")

                message_placeholder.markdown(full_response)
                st.session_state.messages.append(
                    {"role": "assistant", "content": full_response}
                )

            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.info("Check your API key and try again.")