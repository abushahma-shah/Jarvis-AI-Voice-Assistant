import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibrary
from google import genai
import time

recognizer = sr.Recognizer()
client = genai.Client()


def speak(text):
    if not text:
        return
    try:
        tts_engine = pyttsx3.init()
        tts_engine.setProperty("rate", 175)
        tts_engine.say(text)
        tts_engine.runAndWait()
        tts_engine.stop()
    except Exception as e:
        print("TTS Error:", e)


MODELS = [
    "gemini-3.8-flash",
    "gemini-3.7-flash",
    "gemini-3.5-flash",
    "gemini-3.5-flash-lite",
    "gemini-2.5-flash",
]


def ask_ai(prompt):
    instruction = (
        "Answer concisely in 2-3 short plain-text sentences suitable "
        "for a voice assistant (no bullet points or markdown): " + prompt
    )
    last_error = None

    for attempt in range(2):
        for model_name in MODELS:
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=instruction,
                )
                if response and response.text:
                    return response.text.strip()
            except Exception as e:
                last_error = e
                print(f"Model {model_name} failed:", e)
        if attempt == 0:
            time.sleep(2)

    print("All AI models failed:", last_error)
    return "Sorry, I could not reach the AI service right now."

def processCommand(c):
    cmd = c.lower().strip()
    print("command:", cmd)

    if "open google" in cmd:
        speak("Opening Google")
        webbrowser.open("https://google.com")
    elif "open facebook" in cmd:
        speak("Opening Facebook")
        webbrowser.open("https://facebook.com")
    elif "open youtube" in cmd:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open linkedin" in cmd:
        speak("Opening LinkedIn")
        webbrowser.open("https://www.linkedin.com")
    elif cmd.startswith("play"):
        song = cmd.replace("play", "", 1).replace("song", "", 1).strip()
        if not song:
            speak("Please tell me which song to play.")
        elif song in musicLibrary.music:
            speak(f"Playing {song}")
            webbrowser.open(musicLibrary.music[song])
        else:
            speak(f"Sorry, I could not find {song} in your music library.")
    else:
        reply = ask_ai(cmd)
        print("Jarvis:", reply)
        speak(reply)


if __name__ == "__main__":
    speak("Initializing Jarvis....")
    r = sr.Recognizer()
    r.pause_threshold = 0.8

    with sr.Microphone() as source:
        print("Calibrating mic for background noise...")
        r.adjust_for_ambient_noise(source, duration=1)

        while True:
            print("recognizing...")
            try:
                print("Listening...")
                audio = r.listen(source, timeout=3, phrase_time_limit=3)
                word = r.recognize_google(audio)
                if "jarvis" in word.lower():
                    speak("Ya")
                    print("Jarvis Active... Speak now!")
                    audio = r.listen(source, timeout=6, phrase_time_limit=6)
                    command = r.recognize_google(audio)
                    processCommand(command)
            except sr.WaitTimeoutError:
                pass
            except sr.UnknownValueError:
                print("Could not understand audio, try again...")
            except Exception as e:
                print("Error:", e)
            