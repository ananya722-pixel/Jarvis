# 🤖 JARVIS – Python Voice Assistant

**A Beginner-Friendly Python Mega Project**

JARVIS is a Python-based voice assistant designed to interact with users through voice commands. It listens for the wake word "Jarvis", processes spoken instructions, and performs tasks such as opening websites, playing music, fetching news, and generating AI-powered responses.

This project demonstrates practical applications of Python programming, speech recognition, text-to-speech, API integration, and automation.

## ✨ Features

- 🎙️ **Voice Recognition:** Detects user voice commands using Speech Recognition.
- 👋 **Wake Word Detection:** Activates when the user says "Jarvis".
- 🔊 **Voice Responses:** Responds using text-to-speech technology.
- 🌐 **Website Automation:** Opens websites based on voice commands.
- 🎵 **Music Playback:** Plays music using a custom music library.
- 📰 **News Updates:** Fetches news using API requests.
- 🤖 **AI Responses:** Generates responses using OpenAI integration.
- 🔁 **Continuous Interaction:** Keeps listening for commands until the user terminates the program.

## ⚙️ Workflow

### 1. Initialization
- Displays the message: `Initializing Jarvis....`
- Starts listening for the wake word "Jarvis".
- Acknowledges activation with the response: `Ya.`

### 2. Command Processing
After activation, JARVIS listens to the user's command and identifies the requested action, such as:
- Opening websites.
- Playing music.
- Fetching the latest news.
- Generating AI-powered responses.

### 3. Speech Output
- Converts generated responses into speech using `pyttsx3` or `gTTS`.
- Uses `pygame` for audio playback.
- Continues the interaction until the user exits the program.

### 4. Continuous Listening
After completing a command, JARVIS returns to wake-word detection and waits for the next instruction.

## 🛠️ Technologies & Libraries

| Library | Purpose |
|---|---|
| `speech_recognition` | Recognizes spoken commands |
| `webbrowser` | Opens websites |
| `pyttsx3` | Converts text into speech |
| `gTTS` | Generates speech from text |
| `pygame` | Plays generated audio |
| `requests` | Makes API requests |
| `openai` | Integrates AI-powered responses |
| `os` | Handles operating system operations |
| `musicLibrary` | Manages music playback |

## 📁 Project Structure

```text
JARVIS/
│
├── main.py
├── musicLibrary.py
├── .gitignore
├── README.md
└── .venv/              # Local virtual environment (not uploaded)
```

*Note: The project structure may expand as additional features are implemented.*

## 🚀 Installation & Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/ananya722-pixel/Jarvis.git
```

### Step 2: Navigate to the Project

```bash
cd Jarvis
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install SpeechRecognition pyttsx3 pygame requests openai gTTS
```

You may also need to install PyAudio for microphone input:

```bash
pip install pyaudio
```

### Step 5: Configure API Keys

If you use OpenAI or a news API, configure your API keys through environment variables or a `.env` file.

**Never upload API keys or `.env` files to GitHub.**

### Step 6: Run JARVIS

```bash
python main.py
```

## 🎯 Learning Objectives

This mega project helps beginners understand:

- Python functions and modules.
- Voice recognition and audio processing.
- Text-to-speech conversion.
- Working with external APIs.
- Python automation.
- Conditional statements and loops.
- Integrating multiple Python libraries.
- Building real-world Python applications.

## 🔮 Future Improvements

- Add more natural conversations.
- Improve wake-word detection.
- Integrate additional AI capabilities.
- Add weather information.
- Implement system-level automation.
- Improve error handling and voice recognition accuracy.
- Build a graphical user interface.

## 👩‍💻 Author

**Ananya Gupta**

B.Tech CSE (Artificial Intelligence)

GitHub: [@ananya722-pixel](https://github.com/ananya722-pixel)

## 📌 Project Status

🚧 **Under Development**

JARVIS is an ongoing learning project focused on exploring Python programming, voice-based automation, and AI integration.

---

⭐ If you find this project interesting, consider giving the repository a star!
