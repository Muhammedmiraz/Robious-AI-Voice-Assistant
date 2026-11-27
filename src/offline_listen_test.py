import speech_recognition as sr
from vosk import Model, KaldiRecognizer
import json

# ==========================================
# ROBIOUS AI - OFFLINE VOICE RECOGNITION
# ==========================================

MODEL_PATH = "models/vosk-model-small-en-us-0.15"

print("Loading offline English model...")
model = Model(MODEL_PATH)

mic = sr.Recognizer()

# Microphone settings
mic.energy_threshold = 300
mic.dynamic_energy_threshold = True
mic.pause_threshold = 0.8

print("=" * 45)
print(" ROBIOUS AI VOICE ASSISTANT")
print(" Offline English Recognition")
print("=" * 45)
print("System: READY")
print("Say 'exit' to stop.\n")


while True:

    # Create recognizer for each recording
    recognizer = KaldiRecognizer(model, 16000)

    try:
        with sr.Microphone() as source:

            print("Calibrating microphone...")
            mic.adjust_for_ambient_noise(source, duration=0.7)

            print("Listening... Speak slowly and clearly.")

            audio = mic.listen(
                source,
                timeout=5,
                phrase_time_limit=6
            )

        # Convert audio for Vosk
        audio_data = audio.get_raw_data(
            convert_rate=16000,
            convert_width=2
        )

        print("Processing...")

        recognizer.AcceptWaveform(audio_data)

        result = json.loads(recognizer.Result())
        recognized_text = result.get("text", "").strip()

        if recognized_text:
            print(f"\nYou: {recognized_text}\n")

            if "exit" in recognized_text.lower():
                print("Assistant: Goodbye!")
                break

        else:
            print("Sorry, no speech detected.\n")

    except sr.WaitTimeoutError:
        print("No speech detected. Try again.\n")

    except Exception as e:
        print("Error:", e)
        