import speech_recognition as sr
import pyttsx3

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def listen():
    with sr.Microphone() as source:
        print("🎙️ Speak your message...")
        audio = recognizer.listen(source)
        try:
            text = recognizer.recognize_google(audio)
            print(f"You said: {text}")
            return text
        except:
            return "Sorry, I couldn’t understand that."

def speak(text):
    engine.say(text)
    engine.runAndWait()
