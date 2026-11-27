import speech_recognition as sr

r = sr.Recognizer()

with sr.Microphone() as source:
    print("Speak now...")
    audio = r.listen(source, timeout=5, phrase_time_limit=5)

    print("Voice captured successfully!")
    print("Audio length:", len(audio.frame_data))