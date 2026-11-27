from faster_whisper import WhisperModel

print("Loading Malayalam-capable model...")

model = WhisperModel(
    "small",
    device="cpu",
    compute_type="int8"
)

print("\nModel ready!")
print("Transcribing Malayalam audio...")

segments, info = model.transcribe(
    "malayalam_audio.wav",
    language="ml"
)

for segment in segments:
    print(segment.text)

print("\nMalayalam transcription complete!")