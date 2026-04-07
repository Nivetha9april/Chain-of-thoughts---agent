# General-Purpose Reasoning Engine

This is a Streamlit application that uses the Groq API with the llama-3.3-70b-versatile model to solve any user query (logical, technical, or creative) using a structured Chain of Thought (CoT) approach, formatted as a professional academic explanation with LaTeX mathematical notation.

## Features
- Zero-Shot Chain of Thought reasoning
- LaTeX rendering for mathematical equations
- Step-by-step hierarchical explanations
- Chat-like interface with reasoning display

## Setup

1. Install dependencies: `pip install -r requirements.txt`

2. Get a Groq API key from https://groq.com/

3. Create a .env file in the root directory and add your API key: `GROQ_API_KEY=your_actual_key`

## Run

`streamlit run app.py`

## Usage

Enter any query in the chat input field. The app will provide a detailed, academic-style explanation with proper formatting and LaTeX equations where applicable.