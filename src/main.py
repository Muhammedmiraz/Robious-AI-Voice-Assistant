import speech_recognition as sr
from vosk import Model, KaldiRecognizer
import pyttsx3
import json

from response_engine import get_response


# ==========================================
# ROBIOUS AI - VOICE ASSISTANT
# ==========================================

MODEL_PATH = "models/vosk-model-small-en-us-0.15"

print("Loading AI system...")

model = Model(MODEL_PATH)

# Text-to-speech setup
speaker = pyttsx3.init()
speaker.setProperty("rate", 175)
speaker.setProperty("volume", 1.0)

# Microphone setup
mic = sr.Recognizer()
mic.energy_threshold = 200
mic.dynamic_energy_threshold = True
mic.pause_threshold = 0.5


def speak(text):
    print("Robious AI:", text)
    speaker.say(text)
    speaker.runAndWait()


print("=" * 45)
print(" ROBIOUS AI VOICE ASSISTANT")
print("=" * 45)

speak("Robious AI is ready. Welcome to Robious Innovations.")

while True:

    recognizer = KaldiRecognizer(model, 16000)

    try:
        with sr.Microphone() as source:

            mic.adjust_for_ambient_noise(source, duration=0.5)

            print("\nListening...")

            audio = mic.listen(
                source,
                timeout=8,
                phrase_time_limit=10
            )

        audio_data = audio.get_raw_data(
            convert_rate=16000,
            convert_width=2
        )

        recognizer.AcceptWaveform(audio_data)

        result = json.loads(recognizer.Result())
        user_text = result.get("text", "").strip()
        corrections = {
            "robys innovation": "robious innovations",
            "robys innovation": "robious innovations",
            "robious innov": "robious innovations",
            "roby's innovations": "robious innovations",
            "robious innovations": "robious innovations",
            "roby as innovations": "robious innovations",
            "roby ass innovations": "robious innovations",
            "roby is innovations": "robious innovations",
        }
        for wrong, correct in corrections.items():
            user_text = user_text.replace(wrong, correct)

        if not user_text:
            print("No speech recognized.")
            continue

        print("You:", user_text)

        # Stop command
        if user_text.lower() in ["exit", "quit", "stop assistant"]:
            speak("Thank you for visiting Robious Innovations. Goodbye!")
            break

        # Get response from response engine
        response = get_response(user_text)

        # Speak response
        speak(response)

    except sr.WaitTimeoutError:
        print("No speech detected. Listening again...")

    except KeyboardInterrupt:
        print("\nAssistant stopped.")
        break

    except Exception as e:
        print("Error:", e)