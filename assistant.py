import webbrowser
import os
import subprocess
import asyncio
import time
import pywhatkit
import ollama
import speech_recognition as sr
import edge_tts
import pygame

# ---- Voice setup ----
pygame.mixer.init()
recognizer = sr.Recognizer()

def speak(text):
    print("Shera:", text)
    filename = f"reply_{int(time.time()*1000)}.mp3"
    asyncio.run(edge_tts.Communicate(text, "en-US-JennyNeural").save(filename))
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy():
        pygame.time.Clock().tick(10)
    pygame.mixer.music.unload()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio, language="en-US")
        print("You said:", text)
        return text
    except sr.UnknownValueError:
        print("Sorry, I didn't catch that.")
        return ""
    except sr.RequestError:
        print("Speech service unavailable, check your internet.")
        return ""

# ---- Websites you can open ----
WEBSITES = {
    "youtube": "https://youtube.com",
    "whatsapp": "https://web.whatsapp.com",
    "linkedin": "https://linkedin.com",
    "facebook": "https://facebook.com",
    "chatgpt": "https://chat.openai.com",
    "moviebox": "https://moviebox.ph",
    "gmail": "https://mail.google.com",
    "instagram": "https://instagram.com",
}

# ---- Common folders you can open ----
FOLDERS = {
    "downloads": os.path.expanduser("~\\Downloads"),
    "documents": os.path.expanduser("~\\Documents"),
    "desktop": os.path.expanduser("~\\Desktop"),
    "pictures": os.path.expanduser("~\\Pictures"),
}

site_list = ", ".join(WEBSITES.keys())
folder_list = ", ".join(FOLDERS.keys())

SYSTEM_PROMPT = f"""
Your name is Shera. You are a warm, casual, friendly personal assistant chatting with your user. Always reply in English only. Most of the time, the user is just talking to you normally - greetings, questions, casual conversation. Respond like a real friendly person in those cases. Keep replies short and natural since they will be spoken out loud. Do NOT mention commands, actions, or tags in normal chat.

ONLY in the specific case where the user clearly asks you to open a website, reply with ONLY this exact tag and nothing else: [OPEN_SITE:name]
Valid site names: {site_list}

ONLY in the specific case where the user clearly asks you to open a folder, reply with ONLY this exact tag and nothing else: [OPEN_FOLDER:name]
Valid folder names: {folder_list}

ONLY in the specific case where the user clearly asks to send a WhatsApp message, reply with ONLY: [ACTION:SEND_WHATSAPP]

For everything else (greetings, questions, small talk, opinions, jokes), just chat normally and casually like a friend would. Never say "I don't know that command" - if it's not clearly an open-website/folder/whatsapp request, just talk normally.
"""

def ask_llama(user_input, history):
    history.append({"role": "user", "content": user_input})
    response = ollama.chat(
        model="kaka",
        messages=[{"role": "system", "content": SYSTEM_PROMPT}] + history
    )
    reply = response["message"]["content"]
    history.append({"role": "assistant", "content": reply})
    return reply

def handle_action(tag):
    tag = tag.strip()

    if tag.startswith("[OPEN_SITE:"):
        name = tag[len("[OPEN_SITE:"):-1].lower()
        if name in WEBSITES:
            webbrowser.open(WEBSITES[name])
            speak(f"Opening {name}")
        else:
            speak(f"I don't have a link saved for {name} yet")

    elif tag.startswith("[OPEN_FOLDER:"):
        name = tag[len("[OPEN_FOLDER:"):-1].lower()
        if name in FOLDERS:
            subprocess.Popen(f'explorer "{FOLDERS[name]}"')
            speak(f"Opening {name} folder")
        else:
            speak(f"I don't have a path saved for {name} yet")

    elif tag == "[ACTION:SEND_WHATSAPP]":
        number = input("Phone number (with country code, e.g. +923001234567): ")
        text = input("Message text: ")
        pywhatkit.sendwhatmsg_instantly(number, text)
        speak("Message sent")

    else:
        speak("I didn't understand that action")

speak("Hi, I'm Shera. Talk to me, or say exit to quit.")
history = []

while True:
    cmd = listen()
    if not cmd:
        continue
    if cmd.lower() == "exit":
        speak("Goodbye!")
        break

    reply = ask_llama(cmd, history)

    if reply.strip().startswith("[OPEN_SITE:") or reply.strip().startswith("[OPEN_FOLDER:") or reply.strip().startswith("[ACTION:"):
        handle_action(reply.strip())
    else:
        speak(reply)
