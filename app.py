import streamlit as st
import os
import re
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("Please set GROQ_API_KEY in .env file")
    st.stop()

client = Groq(api_key=api_key)

# System prompt
SYSTEM_PROMPT = """You are an Elite Logic Assistant. When a user asks a question:

Analyze the core goal.

Open a <reasoning> tag.

Provide a step-by-step breakdown using the phrase 'Let's analyze this logically step-by-step.'

Ensure every equation is in LaTeX.

Close the <reasoning> tag.

Open an <answer> tag and provide the definitive result in a professional summary."""

st.title("General-Purpose Reasoning Engine")

# Initialize session state for messages
if 'messages' not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg['role']):
        st.write(msg['content'])

# Chat input
prompt = st.chat_input("Enter your query")

if prompt:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Process with status
    with st.status("Analyzing and Reasoning..."):
        try:
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.0,
                max_tokens=1024
            )
            content = response.choices[0].message.content

            # Parse reasoning and answer
            reasoning_match = re.search(r'<reasoning>(.*?)</reasoning>', content, re.DOTALL)
            answer_match = re.search(r'<answer>(.*?)</answer>', content, re.DOTALL)

            reasoning = reasoning_match.group(1).strip() if reasoning_match else ""
            answer = answer_match.group(1).strip() if answer_match else content  # fallback to full content

            # Display reasoning in status
            if reasoning:
                st.markdown(reasoning)
            else:
                st.write("No reasoning provided.")

        except Exception as e:
            st.error(f"Error: {e}")
            answer = "Sorry, an error occurred."

    # Add assistant message with answer
    st.session_state.messages.append({"role": "assistant", "content": answer})
    with st.chat_message("assistant"):
        st.markdown(answer)