import warnings
warnings.filterwarnings('ignore')
import streamlit as st
from llm_providers import run_llm

st.set_page_config(page_title="My First AI Chat Assistant", page_icon="🤖")
st.title("🤖 My First AI Chat Assistant")

# ==========================
# Sidebar
# ==========================
with st.sidebar:

    st.title("⚙️ Settings")

    provider = st.selectbox(
        "LLM Provider",
        ["openai", "gemini"]
    )

    st.divider()

    # Reset conversation
    if st.button("🔄 Reset Conversation"):
        st.session_state["history"] = [
            {
                "role": "assistant",
                "content": "Conversation Reset 🔄️, How can I help you today?"
            }
        ]
        st.rerun() 

    st.markdown("### About")
    st.write("My First AI Chat Assistant. This chat assistant is created with simple python programming. We will soon launch the version v2 with advancements to it..")

# Initializing memory for chat conversation
if "history" not in st.session_state:
    st.session_state["history"] = [{"role":"assistant", "content": "Hi👋, I am your chat assistant🤖, How can I help you today?"}]


# Display chat history
for msg in st.session_state["history"]:
    st.chat_message(msg["role"]).markdown(msg["content"])

# User Input
if prompt := st.chat_input("Type your message here..."):
    #Add user message
    st.session_state["history"].append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    # Run chosen provider
    try:
        with st.spinner("🤖 Thinking..."):
            reply = run_llm(
                st.session_state["history"],
                provider
            )
    except Exception as e:
        reply = f"❌ Error: {str(e)}"        

    # Add chat assistant response
    st.session_state["history"].append({"role": "assistant", "content": reply}) 
    st.chat_message("assistant").markdown(reply) 