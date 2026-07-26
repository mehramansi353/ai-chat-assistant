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
- 🛠️ Modular and easy-to-extend architecture

---

## 🏗️ Project Architecture

```text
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
```

---

## 📂 Project Structure

```text
ai-chat-assistant/
│
├── app.py
├── llm_providers.py
├── config.json
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
│
├── assets/
│   ├── screenshots/
│   └── demo/
│
└── demo_video/
    └── AI_Chat_Assistant.mp4
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core Programming Language |
| Streamlit | User Interface |
| OpenAI SDK | OpenAI Integration |
| Google GenAI SDK | Google Gemini Integration |
| python-dotenv | Environment Variable Management |

---

## ⚙️ Configuration

The application uses the `config.json` file to configure:

- AI Provider
- Model Name
- Temperature
- Top-P
- Max Tokens

This keeps model configuration separate from the application code.

---

## 🔐 Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_openai_api_key
GEMINI_API_KEY=your_gemini_api_key
```

---

## ▶️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/mehramansi353/ai-chat-assistant.git
```

### 2. Move into the project directory

```bash
cd ai-chat-assistant
```

### 3. Create a virtual environment

```bash
python -m venv myenv
```

### 4. Activate the virtual environment

**Windows**

```bash
myenv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

---

## 🎥 Demo

A demonstration video of the application is included in the `demo_video` folder.

---

## 📈 Future Enhancements

- Claude support
- Ollama integration
- Streaming responses
- Download chat history
- Custom system prompts
- Model selection
- Dark mode improvements
- RAG-based document chat

---

## 📚 Learning Outcomes

This project helped me gain hands-on experience with:

- Building AI-powered applications using Streamlit
- Integrating multiple LLM providers
- Managing conversation history
- Configuration-driven application design
- API integration using Python SDKs
- Modular application architecture
- Environment variable management
- Basic exception handling in AI applications

---

## 👨‍💻 Author

**Mansi Mehra**

Associate Manager | Java Backend Development | AI & GenAI Enthusiast

Currently building practical AI applications while transitioning into AI Engineering.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
