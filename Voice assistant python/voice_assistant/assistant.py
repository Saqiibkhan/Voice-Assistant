import os
import platform
import random
import subprocess
import webbrowser
from datetime import datetime
from typing import Optional

import pyttsx3
import speech_recognition as sr


class VoiceAssistant:
    """Core voice assistant logic with speech recognition, TTS, and commands."""

    def __init__(self) -> None:
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.engine = pyttsx3.init()
        self.engine.setProperty("rate", 170)
        self.engine.setProperty("volume", 1.0)

    def speak(self, text: str) -> None:
        """Speak the provided text using pyttsx3."""
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as exc:
            print(f"Speech error: {exc}")

    def listen(self) -> Optional[str]:
        """Listen to the user and return the recognized text."""
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=10)
            return self.recognizer.recognize_google(audio)
        except sr.WaitTimeoutError:
            return None
        except sr.UnknownValueError:
            return None
        except sr.RequestError:
            return "Speech recognition service is unavailable."
        except Exception as exc:
            print(f"Listening error: {exc}")
            return None

    def get_current_time(self) -> str:
        return datetime.now().strftime("%I:%M %p")

    def get_current_date(self) -> str:
        return datetime.now().strftime("%A, %d %B %Y")

    def tell_joke(self) -> str:
        jokes = [
            "Why do programmers prefer dark mode? Because light reveals their mistakes.",
            "Why do keyboards never get lonely? Because they have lots of keys.",
            "How do you comfort a JavaScript bug? You console it.",
        ]
        return random.choice(jokes)

    def open_website(self, site: str) -> str:
        urls = {
            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "github": "https://www.github.com",
        }
        if site.lower() not in urls:
            return "I can open Google, YouTube, or GitHub only."
        webbrowser.open(urls[site.lower()])
        return f"Opening {site.title()} now."

    def search_google(self, query: str) -> str:
        webbrowser.open(f"https://www.google.com/search?q={query}")
        return f"Searching Google for: {query}"

    def open_app(self, app_name: str) -> str:
        system = platform.system().lower()
        try:
            if system == "windows":
                os.startfile(app_name)  # type: ignore[attr-defined]
            elif system == "darwin":
                subprocess.Popen(["open", app_name])
            else:
                subprocess.Popen(["xdg-open", app_name])
            return f"Opening {app_name}."
        except Exception as exc:
            return f"I could not open {app_name}. Error: {exc}"

    def answer_basic_question(self, question: str) -> str:
        question = question.lower().strip()
        if "your name" in question:
            return "I am your Python voice assistant."
        if "who created you" in question:
            return "I was created as a Python internship portfolio project."
        if "how are you" in question:
            return "I am doing well, thank you."
        if "what time" in question:
            return f"The current time is {self.get_current_time()}."
        if "what date" in question:
            return f"Today is {self.get_current_date()}."
        return "I can answer simple questions about my name, creator, time, and date."

    def handle_command(self, command: str) -> str:
        text = command.lower().strip()

        if any(keyword in text for keyword in ("hello", "hi", "hey")):
            return "Hello! I am your voice assistant. How can I help you today?"
        if "time" in text and "date" not in text:
            return f"The current time is {self.get_current_time()}."
        if "date" in text:
            return f"Today is {self.get_current_date()}."
        if "joke" in text:
            return self.tell_joke()
        if "open google" in text:
            return self.open_website("google")
        if "open youtube" in text:
            return self.open_website("youtube")
        if "open github" in text:
            return self.open_website("github")
        if "search google" in text:
            query = text.replace("search google", "", 1).strip()
            if not query:
                return "Please tell me what to search for."
            return self.search_google(query)
        if "open" in text and "application" not in text:
            app_name = text.replace("open", "", 1).strip()
            if app_name:
                return self.open_app(app_name)
        if "exit" in text or "quit" in text:
            return "Goodbye!"
        return self.answer_basic_question(text)

    def greet(self) -> str:
        return "Hello! I am ready to help. You can ask me for the time, date, websites, jokes, or to open apps."
