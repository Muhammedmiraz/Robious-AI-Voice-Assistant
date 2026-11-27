import pyaudio
import json
from vosk import Model, KaldiRecognizer

MODEL_PATH = r"models\vosk-model-en-us-0.42-gigaspeech"

SAMPLE_RATE = 16000
CHUNK_SIZE = 4000

print("Loading large Vosk model... Please wait.")
model = Model(MODEL_PATH)
print("Large model loaded successfully!")

recognizer = KaldiRecognizer(model, SAMPLE_RATE)
recognizer.SetWords(True)

audio = pyaudio.PyAudio()

stream = audio.open(
    format=pyaudio.paInt16,
    channels=1,
    rate=SAMPLE_RATE,
    input=True,
    frames_per_buffer=CHUNK_SIZE
)

print("\n=== CONTINUOUS LARGE MODEL MICROPHONE TEST ===")
print("Speak naturally in English.")
print("Pause normally between sentences.")
print("Press Ctrl + C to stop.\n")

stream.start_stream()

try:
    while True:
        data = stream.read(CHUNK_SIZE, exception_on_overflow=False)

        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            text = result.get("text", "").strip()

            if text:
                print("\nYou said:", text)
                print("-" * 50)

        else:
            partial = json.loads(recognizer.PartialResult())
            partial_text = partial.get("partial", "").strip()

            if partial_text:
                print("Listening:", partial_text, end="\r")

except KeyboardInterrupt:
    print("\n\nMicrophone test stopped.")

finally:
    stream.stop_stream()
    stream.close()
    audio.terminate()