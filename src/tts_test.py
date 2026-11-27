import pyttsx3
import time

messages = [
    "Welcome to Robious Innovations.",
    "We provide robotics, artificial intelligence and engineering project assistance.",
    "We also offer workshops, internships and technology training."
]

for message in messages:
    speaker = pyttsx3.init()
    speaker.setProperty("volume", 1.0)
    speaker.setProperty("rate", 150)

    print("Speaking:", message)

    speaker.say(message)
    speaker.runAndWait()
    speaker.stop()

    del speaker
    time.sleep(1)

print("Voice test completed.")