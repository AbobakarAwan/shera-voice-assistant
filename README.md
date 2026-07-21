# Shera - Local Voice AI Assistant

Shera is a personal voice assistant that runs **entirely on your own computer**. It uses a local AI model (via [Ollama](https://ollama.com)) to understand what you say, responds out loud using natural-sounding text-to-speech, and can open websites, open folders, and send WhatsApp messages on command.

- 100% free, no API keys needed
- AI model runs offline on your PC (via Ollama)
- Talk to it with your voice, it talks back
- Opens websites (YouTube, WhatsApp, LinkedIn, Facebook, ChatGPT, Instagram, Gmail, etc.)
- Opens common folders (Downloads, Documents, Desktop, Pictures)
- Sends WhatsApp messages on request

---

## Requirements

- Windows 10/11
- Python 3.11 or newer
- A working microphone and speakers
- Internet connection (only used for speech recognition and text-to-speech voice — the AI brain itself runs offline)

---

## Setup Instructions

### 1. Install Python

Download and install Python from [python.org/downloads](https://python.org/downloads).
**Important:** On the first installer screen, check the box **"Add Python to PATH"**.

Verify it installed:
```bash
python --version
```

### 2. Install Ollama

Download and install Ollama from [ollama.com/download](https://ollama.com/download).

Verify it installed:
```bash
ollama --version
```

### 3. Download the base AI model

```bash
ollama pull llama3.2
```

This downloads a free ~2GB model that runs fully offline on your PC.

### 4. Clone this repository

```bash
git clone https://github.com/YOUR_USERNAME/shera-assistant.git
cd shera-assistant
```

### 5. Install Python dependencies

```bash
pip install -r requirements.txt
```

> **Note:** If `pyaudio` fails to install, run this instead:
> ```bash
> pip install pipwin
> pipwin install pyaudio
> ```

### 6. Create Shera's custom AI personality

```bash
ollama create kaka -f Modelfile
```

This creates a custom model named `kaka` with Shera's personality baked in. (You can rename it, just also update the `model="kaka"` line inside `assistant.py` to match.)

### 7. Run Shera

```bash
python assistant.py
```

Speak into your microphone. Shera will listen, respond out loud, and take action on requests like "open YouTube" or "open my downloads folder."

Say **"exit"** at any time to quit.

---

## Customizing

### Change the wake responses / personality
Edit the `SYSTEM_PROMPT` variable inside `assistant.py`.

### Add more websites
Add a new line inside the `WEBSITES` dictionary in `assistant.py`:
```python
"spotify": "https://open.spotify.com",
```

### Add more folders
Add a new line inside the `FOLDERS` dictionary in `assistant.py`:
```python
"music": os.path.expanduser("~\\Music"),
```

### Change the voice
Shera uses Microsoft Edge's free neural text-to-speech voices. Find more voice options with:
```bash
edge-tts --list-voices
```
Then update the voice name inside the `speak()` function in `assistant.py`.

### Use a faster (lighter) AI model
If responses feel slow, use a smaller model:
```bash
ollama pull llama3.2:1b
```
Then update the first line of `Modelfile` to `FROM llama3.2:1b` and re-run:
```bash
ollama create kaka -f Modelfile
```

---

## How it works

1. Your voice is captured by the microphone and converted to text (Google Speech Recognition).
2. The text is sent to your local `kaka` model (running through Ollama) along with a system prompt describing Shera's personality and available actions.
3. If the AI's reply matches a special action tag (like `[OPEN_SITE:youtube]`), Python performs that real action on your computer.
4. Otherwise, the AI's reply is spoken back to you using Edge TTS (natural-sounding voice) and pygame (audio playback).

---

## Project Structure

```
shera-assistant/
├── assistant.py       # Main assistant script
├── Modelfile           # Defines Shera's AI personality for Ollama
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

---

## Disclaimer

This project uses Google's free speech recognition API and Microsoft Edge's free TTS voices, both of which require an internet connection despite the core AI model running offline. WhatsApp messaging uses the `pywhatkit` library, which relies on WhatsApp Web being logged in in your default browser.
