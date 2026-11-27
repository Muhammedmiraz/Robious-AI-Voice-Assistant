# ==========================================
# ROBIOUS AI - INTERACTIVE CHAT TEST
# ==========================================

from robious_brain import ask_robious


print("=" * 50)
print("       ROBIOUS AI - RECEPTION ASSISTANT")
print("=" * 50)
print("Ask me anything about Robious Innovations.")
print("Type 'exit' to end the conversation.\n")

while True:

    question = input("You: ").strip()

    if question.lower() in ["exit", "quit", "bye"]:
        print("\nRobious AI: Thank you for visiting Robious Innovations. Have a great day!")
        break

    if not question:
        continue

    intent, answer = ask_robious(question)

    print(f"\n[Detected intent: {intent}]")
    print(f"Robious AI: {answer}\n")