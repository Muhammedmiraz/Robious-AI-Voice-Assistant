from gtts import gTTS
import os

text = "റോബിയസ് ഇന്നൊവേഷൻസിലേക്ക് സ്വാഗതം. ഞാൻ നിങ്ങളെ എങ്ങനെ സഹായിക്കും?"

print("Generating Malayalam voice...")

tts = gTTS(text=text, lang="ml")

output_path = os.path.join("audio", "malayalam_response.mp3")
tts.save(output_path)

print("Voice generated successfully!")
print("Saved at:", os.path.abspath(output_path))

os.startfile(os.path.abspath(output_path))