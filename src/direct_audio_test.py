import json
import wave
import subprocess
import os
from vosk import Model, KaldiRecognizer

MODEL_PATH = r"models\vosk-model-en-us-0.42-gigaspeech"
AUDIO_PATH = "robious_test_2.mp3"
FFMPEG_PATH = r"models\ffmpeg-master-latest-win64-lgpl\bin\ffmpeg.exe"

print("Loading large Vosk model...")
model = Model(MODEL_PATH)
print("Model loaded successfully!")

print("Converting MP3 to WAV...")

wav_path = "robious_test_converted.wav"

subprocess.run([
    FFMPEG_PATH,
    "-y",
    "-i", AUDIO_PATH,
    "-ar", "16000",
    "-ac", "1",
    "-sample_fmt", "s16",
    wav_path
], check=True)

print("Audio converted successfully!")
print("Starting direct recognition...\n")

with wave.open(wav_path, "rb") as wf:
    recognizer = KaldiRecognizer(model, wf.getframerate())

    while True:
        data = wf.readframes(4000)

        if len(data) == 0:
            break

        recognizer.AcceptWaveform(data)

    result = json.loads(recognizer.FinalResult())

print("=" * 50)
print("FINAL RECOGNITION RESULT:")
print(result.get("text", ""))
print("=" * 50)