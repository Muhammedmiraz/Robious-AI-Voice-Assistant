from vosk import Model, KaldiRecognizer
from pydub import AudioSegment
import json

MODEL_PATH = r"models\vosk-model-en-us-0.42-gigaspeech"
AUDIO_PATH = r"robious_indian_english_test.mp3"

print("Loading large Vosk model...")
model = Model(MODEL_PATH)
print("Model loaded successfully!")

print("Loading MP3 audio...")
audio = AudioSegment.from_mp3(AUDIO_PATH)

# Convert audio to mono, 16 kHz, 16-bit PCM
audio = audio.set_channels(1)
audio = audio.set_frame_rate(16000)
audio = audio.set_sample_width(2)

audio_data = audio.raw_data

print("Audio loaded successfully!")
print("Duration:", len(audio) / 1000, "seconds")

recognizer = KaldiRecognizer(model, 16000)

print("\nRecognizing full audio...")
recognizer.AcceptWaveform(audio_data)

result = json.loads(recognizer.FinalResult())

print("\n" + "=" * 50)
print("RECOGNIZED TEXT:")
print(result.get("text", ""))
print("=" * 50)