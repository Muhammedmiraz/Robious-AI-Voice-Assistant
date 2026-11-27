from robious_brain import ask_robious
from gtts import gTTS
from deep_translator import GoogleTranslator
import os

def speak_malayalam(text):
    tts = gTTS(text=text, lang="ml")
    output_path = os.path.join("audio", "malayalam_response.mp3")
    tts.save(output_path)
    os.startfile(os.path.abspath(output_path))

def translate_to_english(text):
    return GoogleTranslator(source="auto", target="en").translate(text)

def translate_to_malayalam(text):
    try:
        return GoogleTranslator(source="en", target="ml").translate(text)
    except Exception as e:
        print("Translation service unavailable:", e)
        return None

print("=" * 50)
print("      ROBIOUS AI - MALAYALAM ASSISTANT")
print("=" * 50)

welcome = "റോബിയസ് ഇന്നൊവേഷൻസിലേക്ക് സ്വാഗതം. ഞാൻ നിങ്ങളെ എങ്ങനെ സഹായിക്കും?"
print("\nRobious AI:", welcome)
speak_malayalam(welcome)

while True:
    question = input("\nനിങ്ങളുടെ ചോദ്യം: ").strip()

    if question.lower() in ["exit", "quit", "bye"]:
        farewell = "റോബിയസ് ഇന്നൊവേഷൻസിലേക്ക് വന്നതിന് നന്ദി. നല്ല ദിവസം ആശംസിക്കുന്നു!"
        print("\nRobious AI:", farewell)
        speak_malayalam(farewell)
        break

    if not question:
        continue

    if any("\u0D00" <= char <= "\u0D7F" for char in question):
        english_question = translate_to_english(question)
    else:
         english_question = question

    intent, english_answer = ask_robious(english_question)

    malayalam_answer = translate_to_malayalam(english_answer)

    if malayalam_answer is None:
        malayalam_answer = "ക്ഷമിക്കണം, ഇപ്പോൾ മറുപടി നൽകാൻ കഴിയുന്നില്ല. ദയവായി വീണ്ടും ശ്രമിക്കുക."

    print("\nDetected intent:", intent)
    print("Robious AI:", malayalam_answer)

    speak_malayalam(malayalam_answer)