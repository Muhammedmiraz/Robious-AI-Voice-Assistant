import speech_recognition as sr
from vosk import Model, KaldiRecognizer
import json

MODEL_PATH = "models/vosk-model-small-en-us-0.15"

print("Loading Vosk...")
model = Model(MODEL_PATH)

mic = sr.Recognizer()
mic.energy_threshold = 200
mic.dynamic_energy_threshold = True
mic.pause_threshold = 0.6

print("\nRobious Continuous Listening Test")
print("Speak or play your test audio.")
print("Press Ctrl + C to stop.\n")

vosk_recognizer = KaldiRecognizer(model, 16000)

try:
    with sr.Microphone(sample_rate=16000) as source:
        mic.adjust_for_ambient_noise(source, duration=1)

        while True:
            print("Listening...")
            audio = mic.listen(source, timeout=None, phrase_time_limit=12)

            audio_data = audio.get_raw_data(
                convert_rate=16000,
                convert_width=2
            )

            vosk_recognizer.AcceptWaveform(audio_data)

            result = json.loads(vosk_recognizer.Result())
            text = result.get("text", "").strip()

            if text:
                print("Recognized:", text)

except KeyboardInterrupt:
    print("\nTest stopped.")