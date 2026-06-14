# Voice Assistant Desktop App

A modern Python desktop voice assistant built for an internship portfolio. It uses SpeechRecognition for speech input, pyttsx3 for speech output, and Tkinter for a polished desktop interface.

## Features
- Greet the user
- Tell the current time and date
- Open Google, YouTube, and GitHub
- Search Google
- Open applications
- Tell jokes
- Answer basic questions
- Exit on command
- Live conversation history in the GUI

## Project Structure
voice_assistant/
  __init__.py
  assistant.py
  ui.py
main.py
requirements.txt
README.md

## Installation
1. Clone or download this project.
2. Create a virtual environment:
   python -m venv venv
3. Activate it:
   - Windows: venv\Scripts\activate
   - macOS/Linux: source venv/bin/activate
4. Install dependencies:
   pip install -r requirements.txt

## Usage
1. Run the application:
   python main.py
2. Type a command or click Listen to speak.
3. Ask for the time, date, jokes, or websites.

## Notes
- On Windows, you may need to install Microsoft Visual C++ Build Tools for some dependencies.
- For microphone support, ensure your default input device is working.

## Screenshots
Add screenshots of the app here:
1. Main GUI
2. Conversation history panel
3. Voice command result
