# 🤖 Robious AI – Voice Assistant

A Python-based voice assistant prototype developed for Robious Innovations, designed to support reception and visitor interaction through voice communication.

The assistant uses speech recognition, intent detection, a knowledge base, and text-to-speech to answer questions about the company's services and programs.

## 🚀 Features

- 🎙️ Voice-based interaction
- 🗣️ English speech recognition
- 🔊 English text-to-speech responses
- 🧠 Intent detection system
- 📚 Company knowledge base
- 🤖 Automated responses about company services
- 🇮🇳 Malayalam language support – development in progress
- 🔌 Modular Python architecture

## 🛠️ Technology Stack

- Python
- Vosk – speech recognition
- PyAudio – microphone input
- pyttsx3 – English text-to-speech
- gTTS – Malayalam speech output testing
- Faster-Whisper – multilingual speech recognition testing
- Transformers – offline translation development
- PyTorch
- Deep Translator – translation experiments

## 🏢 Knowledge Base

The assistant is designed to answer questions related to:

- Robotics & Automation
- Artificial Intelligence & Machine Learning
- IoT & Embedded Systems
- Robotics Lab Setup
- Engineering Project Assistance
- Workshops & Boot Camps
- Internship Programs
- Skill Development
- Faculty Development Programs
- On-the-Job Training
- Company Information & Contact Details

## 📂 Project Structure

```text
Robious_AI_Assistant/
│
├── src/
│   ├── intent_engine.py
│   ├── knowledge_base.py
│   ├── robious_brain.py
│   ├── voice_chat_test.py
│   ├── chat_test.py
│   └── malayalam_chat_test.py
│
├── audio/
├── config/
├── knowledge/
├── models/
├── .gitignore
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR-USERNAME/Robious-AI-Voice-Assistant.git
```

Navigate into the project directory:

```bash
cd Robious_AI_Assistant
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install vosk pyaudio pyttsx3 SpeechRecognition gtts faster-whisper transformers sentencepiece torch
```

> AI speech and translation models may need to be downloaded separately before use.

## ▶️ Running the Assistant

Run the English voice assistant:

```bash
python src/voice_chat_test.py
```

Run the text chat version:

```bash
python src/chat_test.py
```

## 🌐 Language Development

### English
- Speech recognition tested
- Voice responses tested
- Knowledge base integration working

### Malayalam
- Malayalam speech recognition experiments
- Malayalam text-to-speech testing
- Malayalam conversation system under development
- Offline translation integration in progress

## 🎯 Project Goal

Develop a voice-enabled AI reception assistant that can interact with visitors, answer questions about Robious Innovations, and eventually support multilingual conversations.

The long-term goal is to integrate the assistant with a reception robot platform.

## 👨‍💻 Developer

**Muhammed Miraz P**

BCA – Robotics, Machine Learning & Artificial Intelligence

---

*This project is actively under development.*