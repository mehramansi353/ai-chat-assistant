# 🤖 AI Chat Assistant

A Streamlit-based AI Chat Assistant that enables users to interact with multiple Large Language Models (LLMs) through a simple and intuitive chat interface.

The application currently supports **OpenAI** and **Google Gemini**, allowing users to switch between providers while maintaining conversation history within the session.

---

## 🚀 Features

- 💬 Interactive chat interface built with Streamlit
- 🤖 Support for multiple LLM providers
  - OpenAI
  - Google Gemini
- 🔀 Switch AI provider directly from the sidebar
- 📝 Session-based conversation history
- 🔄 Reset conversation with a single click
- ⚙️ Configuration-driven model settings
- 🔐 Secure API key management using environment variables
- ⏳ Loading spinner while generating responses
- 🛠 Modular and easy-to-extend architecture

---

## 🏗 Project Architecture

```

User
│
▼
Streamlit UI (app.py)
│
▼
LLM Router (llm_providers.py)
│
├──────────────► OpenAI API
│
└──────────────► Gemini API

🛠 Tech Stack
Technology	        Purpose
Python	            Core Programming Language
Streamlit	        User Interface
OpenAI SDK	        OpenAI Integration
Google GenAI SDK	Gemini Integration
python-dotenv	    Environment Variable Management

⚙️ Configuration

The application uses a config.json file to configure:

AI Provider
Model Name
Temperature
Max Tokens
Top-P

This keeps model configuration separate from the application code.

🔐 Environment Variables

Create a .env file in the project root.

OPENAI_API_KEY=your_openai_api_key
GEMINI_API_KEY=your_gemini_api_key


▶️ Installation

1. Clone the repository

- git clone https://github.com/<your-username>/ai-chat-assistant.git

2. Move into the project directory

 cd ai-chat-assistant

3. Create a virtual environment

 python -m venv myenv

4. Activate the environment

 Windows

  myenv\Scripts\activate

5. Install dependencies

 pip install -r requirements.txt

6. Run the application

 streamlit run app.py

🎥 Demo
A demo video of the application is included in the repository under the demo_video folder. 

📈 Future Enhancements
 Claude support
 Ollama integration
 Streaming responses
 Download chat history
 Custom system prompts
 Model selection
 Dark mode improvements
 RAG-based document chat

📚 Learning Outcomes

This project helped me gain hands-on experience with:

 Building AI-powered applications using Streamlit
 Integrating multiple LLM providers
 Managing conversation history
 Configuration-driven application design
 API integration using Python SDKs
 Modular application architecture
 Environment variable management
 Basic exception handling in AI applications

👨‍💻 Author

Mansi Mehra

Associate Manager | Java Backend Development | AI & GenAI Enthusiast

Currently building practical AI applications while transitioning into AI Engineering.


⭐ If you found this project helpful, consider giving it a star!

---

# Why I wrote it this way

There are a few deliberate choices here:

- It explains **what the project does** before diving into technical details.
- The architecture section helps readers understand the flow without reading the code.
- The installation guide is simple enough for someone to clone and run the project.
- The "Learning Outcomes" section is particularly useful because it reflects your growth and is something recruiters often appreciate in portfolio projects.
- The "Future Enhancements" section shows that you already have ideas for evolving the project without making Version 1.0 feel incomplete.

## One suggestion before you commit

Since this is your **first AI portfolio project**, I would avoid including phrases like *"Capstone Project"* or *"IIT Patna Assignment"* in the README title or introduction.

Instead, present it as an independent software project. During interviews or on LinkedIn, you can certainly mention that it was developed as part of your IIT Patna AI learning journey, but on GitHub it's stronger if the repository stands on its own as a professional project. That's how recruiters tend to evaluate portfolios.

