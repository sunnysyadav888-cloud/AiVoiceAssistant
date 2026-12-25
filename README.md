# 🎙️ Advanced AI Voice Assistant

An AI-powered voice assistant built using Python, Streamlit, Google Gemini API, and Edge-TTS. It listens to your voice, understands your questions, generates intelligent responses, and speaks back to you in a natural AI voice.

🌐 **Live Demo:** [https://aivoiceassistant-cdwuudzhg6k2wrp7ccqq9o.streamlit.app/]

## 🚀 Features

- 🎤 **Voice Input:** Speak directly through your browser microphone.
- 🧠 **AI Intelligence:** Get smart responses powered by Google Gemini.
- 🔊 **Text-to-Speech:** AI responses are converted into natural speech using Edge-TTS.
- 🌍 **Multilingual Support:** English, Hindi, Marathi, Spanish, and French.
- 👨‍💼 **Voice Selection:** Choose between male and female AI voices.
- 💬 **Conversation History:** View previous conversations.
- 💾 **Chat Export:** Download conversation history as a text file.
- 🗑️ **Clear Memory:** Clear chat history whenever you want.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Web interface |
| Google Gemini API | AI response generation |
| Google GenAI SDK | Gemini integration |
| Edge-TTS | AI voice generation |
| Streamlit Mic Recorder | Browser microphone input |
| Python-dotenv | Environment variable management |

## 📂 Project Structure

```text
AiVoiceAssistant/
│
├── app.py
├── requirements.txt
├── .env
└── README.md
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd AiVoiceAssistant
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the environment (Windows)**

```bash
.venv\Scripts\activate
```

**5. Install dependencies**

```bash
pip install -r requirements.txt
```

**6. Configure Gemini API Key**

Create a `.env` file in the project folder:

```env
GEMINI_API_KEY=your_actual_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/).

**7. Run the application**

```bash
streamlit run app.py
```

## 📦 Requirements

```text
streamlit
google-genai
python-dotenv
edge-tts
streamlit-mic-recorder
```

## ☁️ Deployment

This application is deployed using **Streamlit Community Cloud**.

To deploy:
1. Push your project to GitHub.
2. Open [Streamlit Community Cloud](https://share.streamlit.io/).
3. Connect your GitHub repository.
4. Select `app.py` as the main file.
5. Add `GEMINI_API_KEY` under App Settings → Secrets.
6. Deploy your application.

## 🔐 Security

- Never upload your actual API key to GitHub.
- Keep `.env` in your `.gitignore`.
- Configure API keys securely using Streamlit Secrets when deploying.

## 🎯 Project Objective

The main objective of this project is to build an interactive AI-powered voice assistant that makes human-computer interaction easier through speech recognition, intelligent AI responses, and natural voice generation.

## 👨‍💻 Author

**Sunny**

AI & Python Enthusiast | Learning Agentic AI

---

⭐ If you like this project, don't forget to give it a star on GitHub!

