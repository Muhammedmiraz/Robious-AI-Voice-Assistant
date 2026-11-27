import pyttsx3
from robious_brain import ask_robious

# Initialize voice engine

def speak(text):
    speaker = pyttsx3.init()
    speaker.setProperty("rate", 150)
    speaker.setProperty("volume", 1.0)

    print("Robious AI is speaking...")
    speaker.say(text)
    speaker.runAndWait()
    speaker.stop()

    del speaker


# Welcome message
print("=" * 50)
print("       ROBIOUS AI - VOICE ASSISTANT")
print("=" * 50)

welcome = (
    "Hello! Welcome to Robious Innovations. "
    "How can I help you today?"
)

print("\nRobious AI:", welcome)
speak(welcome)

print("\nAsk me anything.")
print("Type exit to end the conversation.\n")


# Conversation loop
while True:
    question = input("You: ").strip()

    if question.lower() in ["exit", "quit", "bye"]:
        farewell = (
            "Thank you for visiting Robious Innovations. "
            "Have a wonderful day!"
        )

        print("\nRobious AI:", farewell)
        speak(farewell)
        break

    if not question:
        continue

    intent, answer = ask_robious(question)

    print(f"\nDetected intent: {intent}")
    print("Robious AI:", answer)

    speak(answer)
    print()