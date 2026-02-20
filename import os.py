import os
import datetime
import webbrowser
import pyautogui
import pyttsx3
import speech_recognition as sr
import pywhatkit
import wikipedia
import openai
import platform

# =========================
# CONFIGURATION
# =========================
openai.api_key = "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"  # Keep this secret!

# Initialize TTS engine
engine = pyttsx3.init()
engine.setProperty('rate', 175)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)  # Change index for male/female

# --- Speak function ---
def talk(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

# --- Listen function ---
def listen():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        listener.adjust_for_ambient_noise(source, duration=1)
        try:
            audio = listener.listen(source, timeout=10, phrase_time_limit=8)
        except sr.WaitTimeoutError:
            print("⏳ Listening timed out — no speech detected.")
            return ""
    try:
        command = listener.recognize_google(audio)
        print(f"🗣 You said: {command}")
        return command.lower()
    except sr.UnknownValueError:
        print("❌ Could not understand.")
        return ""
    except sr.RequestError:
        talk("Sorry, I couldn't reach the speech service.")
        return ""

# --- AI Chat (GPT-5 style) ---
def ai_response(prompt):
    try:
        response = openai.ChatCompletion.create(
            model="gpt-4o",  # GPT-5 style would be `gpt-5` when available
            messages=[{"role": "user", "content": prompt}],
            max_tokens=300
        )
        return response.choices[0].message["content"].strip()
    except Exception as e:
        return f"Error with OpenAI API: {e}"

# --- Close App Function ---
def close_app(app_name):
    system_os = platform.system()
    if system_os == "Windows":
        os.system(f"taskkill /f /im {app_name}.exe")
    elif system_os == "Darwin":  # macOS
        os.system(f"pkill {app_name}")
    elif system_os == "Linux":
        os.system(f"pkill {app_name}")
    else:
        talk("Unsupported operating system.")
        return
    talk(f"{app_name} has been closed.")

# --- Main Jarvis Loop ---
def run_jarvis():
    talk("Jarvis activated. How can I help you?")
    while True:
        command = listen()
        if command == "":
            continue

        # Time & Date
        if "time" in command:
            now = datetime.datetime.now().strftime("%I:%M %p")
            talk(f"The time is {now}")

        elif "date" in command:
            today = datetime.date.today().strftime("%B %d, %Y")
            talk(f"Today's date is {today}")

        # Open websites
        elif "open youtube" in command:
            webbrowser.open("https://www.youtube.com")
            talk("Opening YouTube")

        elif "open google" in command:
            webbrowser.open("https://www.google.com")
            talk("Opening Google")

        # Close apps
        elif "close youtube" in command:
            close_app("chrome")  # Since YouTube runs in Chrome

        elif "close google" in command:
            close_app("chrome")  # Google search is also in browser

        elif "close chrome" in command:
            close_app("chrome")

        elif "close firefox" in command:
            close_app("firefox")

        elif "close vlc" in command:
            close_app("vlc")

        elif "close" in command:
            app_name = command.replace("close", "").strip()
            close_app(app_name)

        # Search & Play
        elif "search" in command:
            query = command.replace("search", "").strip()
            pywhatkit.search(query)
            talk(f"Searching for {query}")

        elif "play" in command:
            song = command.replace("play", "").strip()
            pywhatkit.playonyt(song)
            talk(f"Playing {song} on YouTube")

        # Wikipedia
        elif "wikipedia" in command:
            topic = command.replace("wikipedia", "").strip()
            try:
                info = wikipedia.summary(topic, sentences=2)
                talk(info)
            except:
                talk("Sorry, I couldn't find information on that.")

        # Screenshot
        elif "screenshot" in command:
            img = pyautogui.screenshot()
            img.save("screenshot.png")
            talk("Screenshot taken.")

        # Exit
        elif "exit" in command or "quit" in command or "stop" in command:
            talk("Goodbye sir. Jarvis signing off.")
            break

        # AI Chat
        else:
            reply = ai_response(command)
            talk(reply)


if __name__ == "__main__":
    run_jarvis()