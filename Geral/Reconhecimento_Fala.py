# instalação: SpeechRecognition e PyAudio

import speech_recognition as sr

# Initialize recognizer and microphone
r = sr.Recognizer()
with sr.Microphone() as source:
    print("Listening...")
    audio = r.listen(source)

# Convert speech to text
try:
    print("Recognized: " + r.recognize_google(audio, language="pt-BR"))
except Exception as e:
    print(f"Error: {e}")
