Student Name: Maryam Jibril Ahmed
Student ID: M01063910
Course: CST1510 - CW2 - Multi-Domain Intelligence Platform
Project Description

A fully interactive AI chatbot built using Streamlit and the OpenAI API.
This system allows users to chat with a ChatGPT-style assistant inside a web interface, supporting:
normal chat responses
streaming “typing-style” AI responses
a cybersecurity-specialised AI mode
message history
adjustable model and temperature
This week focused on learning how to integrate large language models into a real application and creating a working front-end using Streamlit.
Features
OpenAI API Integration
Secure API key storage using .streamlit/secrets.toml
Calls the GPT-4o model through the official OpenAI Python SDK
Supports both standard and streaming responses
Interactive Streamlit
Real-time chat interface
User + assistant message bubbles
Message history stored using st.session_state
Sidebar controls:
Model selection (gpt-4o)
Temperature slider
Clear chat button
Message counter
Streaming Response Mode
AI replies appear word-by-word (“typing effect”)
Implemented using stream=True
Uses an empty placeholder container to update text live
Cybersecurity Domain Mode
System prompt sets the model to behave like a cybersecurity expert
Uses MITRE ATT&CK, CVE terminology, threat analysis, and professional tone
Clear, structured, domain-focused answers