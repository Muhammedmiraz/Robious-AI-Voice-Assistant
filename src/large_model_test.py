import speech_recognition as sr
from vosk import Model, KaldiRecognizer
import json

MODEL_PATH = r"models\vosk-model-en-us-0.42-gigaspeech"

print("Loading large Vosk model... Please wait.")
model = Model(MODEL_PATH)
print("Large model loaded successfully!")

mic = sr.Recognizer()
mic.energy_threshold = 200
mic.dynamic_energy_threshold = True
mic.pause_threshold = 1.2

print("\n=== LARGE MODEL SPEECH TEST ===")
print("Speak naturally in English.")
print("Say a complete sentence.")
print("Press Ctrl + C to stop.\n")

try:
    with sr.Microphone(sample_rate=16000) as source:
        mic.adjust_for_ambient_noise(source, duration=1)

        while True:
            print("Listening...")
            audio = mic.listen(source, timeout=None, phrase_time_limit=20)

            audio_data = audio.get_raw_data(
                convert_rate=16000,
                convert_width=2
            )

            recognizer = KaldiRecognizer(model, 16000)
            recognizer.AcceptWaveform(audio_data)

            result = json.loads(recognizer.Result())
            text = result.get("text", "").strip()

            if text:
                print("Recognized:", text)
                print("-" * 40)

except KeyboardInterrupt:
    print("\nTest stopped.")