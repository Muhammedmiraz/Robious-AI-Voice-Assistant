from gtts import gTTS

text = (
    "Good morning, welcome to Robious Innovations. "
    "We provide robotics training, artificial intelligence education, "
    "and hands-on engineering projects for students and institutions."
)

audio = gTTS(text=text, lang="en", tld="co.in", slow=False)
audio.save("robious_test_2.mp3")

print("Test 2 audio created successfully!")