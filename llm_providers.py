import os
import json
from google import genai
from openai import OpenAI
from dotenv import load_dotenv

import warnings
warnings.filterwarnings('ignore')

load_dotenv()

with open("config.json", "r") as f:
    CONFIG = json.load(f)

# Open AI Function
def run_openai(message):
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    response = client.chat.completions.create(
        model=CONFIG["openai"]["model"],
        messages=message,
        temperature=CONFIG["openai"].get("temperature", 0.7),
        max_tokens=CONFIG["openai"].get("max_tokens", 200),
        top_p=CONFIG["openai"].get("top_p", 0.9)
    )
    return response.choices[0].message.content.strip()

# Gemini Function
def run_gemini(prompt):
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    response = client.models.generate_content(
        model=CONFIG["gemini"]["model"],
        contents=prompt,
        config={
            "temperature": CONFIG["gemini"].get("temperature", 0.6),
            "max_output_tokens": CONFIG["gemini"].get("max_tokens", 300),
            "top_p": CONFIG["gemini"].get("top_p", 0.8)
        }
    )

    return response.text.strip()

# Router Function
def run_llm(history, provider):

    if provider == "openai":
        return run_openai(history)
    elif provider == "gemini":
        conversation_text = "\n".join(
            f"{m['role']}: {m['content']}" for m in history
        )
        return run_gemini(conversation_text)
    else:
        return "[ERROR] Invalid provider in config.json"

    