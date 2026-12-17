# 🤖 ChatSphere AI

**An AI-powered conversational chatbot built with LangChain, OpenRouter, and Streamlit, containerized using Docker.**

ChatSphere AI is an intelligent conversational application that allows users to interact with Large Language Models (LLMs) through a simple and user-friendly interface.

The application uses LangChain to manage LLM interactions, OpenRouter to access AI models, and Streamlit to provide an interactive chat interface. Docker makes the application easier to package and run across different environments.

## ✨ Features

- 💬 Interactive AI chat interface
- 🧠 Integration with Large Language Models (LLMs)
- 🔗 LangChain-powered model interaction
- 🌐 OpenRouter API integration
- ⚙️ Configurable AI models
- 🖥️ Streamlit-based user interface
- 🐳 Docker containerization
- 🔐 Environment variable-based API key management

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| LangChain | LLM integration |
| OpenRouter | AI model access |
| Streamlit | User interface |
| Docker | Containerization |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
ChatSphere-AI/
│
├── backend/
│   ├── chatbot.py
│   └── model_manager.py
│
├── app.py
├── config.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .env
└── README.md
```

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/ChatSphere-AI.git
```

### 2. Navigate to the Project

```bash
cd ChatSphere-AI
```

### 3. Create a Virtual Environment

```bash
python3.12 -m venv venv
```

Activate it:

**macOS / Linux**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the root directory:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

Replace the placeholder with your actual OpenRouter API key.

**Important:** Never upload your `.env` file or API keys to GitHub.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

## 🐳 Run with Docker

### Build Docker Image

```bash
docker build -t chatsphere-ai:1.0 .
```

### Run Docker Container

```bash
docker run -d \
  --name chatsphere \
  --env-file .env \
  -p 8501:8501 \
  chatsphere-ai:1.0
```

Access the application:

```text
http://localhost:8501
```

### Stop the Container

```bash
docker stop chatsphere
```

### Remove the Container

```bash
docker rm chatsphere
```

## 🔑 Environment Variables

| Variable | Description |
|---|---|
| OPENROUTER_API_KEY | API key for accessing OpenRouter models |

## 🎯 Project Objectives

- Understand practical integration of Large Language Models.
- Learn how LangChain connects applications with LLMs.
- Build an interactive AI-powered chatbot.
- Understand API-based model access through OpenRouter.
- Learn Docker image creation and container deployment.
- Practice building and managing a modular Python application.

## 🔮 Future Improvements

- Conversation memory
- Chat history management
- Support for multiple AI models
- Improved error handling
- User authentication
- Cloud deployment

## 👨‍💻 Author

**Firoz Khan**

B.Tech Computer Science & Engineering Student

Interested in AI Engineering, Generative AI, LLMs, and Agentic AI.

- GitHub: https://github.com/Firoz7000

---

⭐ If you find this project interesting, consider giving it a star!
