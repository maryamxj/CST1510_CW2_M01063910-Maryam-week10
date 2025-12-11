import streamlit as st
from openai import OpenAI

# 🔒 Protect this page
if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.error("You must be logged in to view this page.")
    if st.button("Go to Login Page"):
        st.switch_page("Home.py")
    st.stop()
    
# Initialize OpenAI client
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# Page configuration
st.set_page_config(
    page_title="ChatGPT - OpenAI API",
    page_icon="💬",
    layout="wide"
)

# Title
st.title("💬 ChatGPT - OpenAI API")
st.caption("Powered by GPT-4o")

with st.sidebar:
    st.subheader("Chat Controls")

    # 1️⃣ Domain selection
    domain = st.selectbox(
        "Select Domain",
        ["Cybersecurity", "Data Science", "IT Operations"]
    )

    if domain == "Cybersecurity":
        system_prompt = """You are a cybersecurity expert assistant.
        Analyze incidents, threats, and provide technical guidance."""
    elif domain == "Data Science":
        system_prompt = """You are a data science expert assistant.
        Help with analysis, visualization, and statistical insights."""
    else:
        system_prompt = """You are an IT operations expert assistant.
        Help troubleshoot issues, optimize systems, and manage tickets."""

    # 2️⃣ Button to reset chat when switching domain
    if st.button("Switch Domain"):
        st.session_state.messages = [
            {"role": "system", "content": system_prompt}
        ]
        st.rerun()

    # 3️⃣ Model selector
    model = st.selectbox("Model", ["gpt-4o", "gpt-4o-mini"], index=0)

    # 4️⃣ Temperature slider
    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=2.0,
        value=1.0,
        step=0.1,
        help="Higher values = more creative"
    )

# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": system_prompt}
    ]

# Display all previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
prompt = st.chat_input("Say something...")

if prompt:
    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Add user message to session state
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Call OpenAI API with streaming
    with st.spinner("Thinking..."):
        completion = client.chat.completions.create(
            model=model,
            messages=st.session_state.messages,
            temperature=temperature,
            stream=True
        )

    # Display streaming response
    with st.chat_message("assistant"):
        container = st.empty()
        full_reply = ""

        for chunk in completion:
            delta = chunk.choices[0].delta
            if delta.content:
                full_reply += delta.content
                container.markdown(full_reply + "▌")  # cursor effect

        # Final response (remove cursor)
        container.markdown(full_reply)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
        "content": full_reply
    })
