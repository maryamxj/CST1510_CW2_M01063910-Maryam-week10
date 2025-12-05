import streamlit as st
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(api_key=st.secrets["OPENAI_API_KEY"])

# Page title
st.title("🛡 Cybersecurity AI Assistant")

# Initialize session state with system prompt
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": """
You are a cybersecurity expert assistant.
- Analyze incidents and threats
- Provide technical guidance
- Explain attack vectors and mitigations
- Use MITRE ATT&CK and CVE terminology
- Prioritize actionable security recommendations
Tone: Professional and technical.
Format: Clear, structured responses.
"""
        }
    ]

# Display previous messages (excluding system prompt)
for msg in st.session_state.messages:
    if msg["role"] != "system":
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# Get user prompt
prompt = st.chat_input("Ask about cybersecurity...")

if prompt:
    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Save user message
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Call OpenAI API
    completion = client.chat.completions.create(
        model="gpt-4o",
        messages=st.session_state.messages
    )

    # Extract assistant response
    response = completion.choices[0].message.content

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(response)

    # Save assistant response
    st.session_state.messages.append({"role": "assistant", "content": response})
