# ==========================================
# ROBIOUS AI - MAIN BRAIN
# ==========================================

from intent_engine import understand_intent
from knowledge_base import get_answer


def ask_robious(question):

    # Step 1: Understand the visitor's question
    intent = understand_intent(question)

    # Step 2: Find the appropriate answer
    answer = get_answer(intent)

    return intent, answer


# ==========================================
# TESTING THE BRAIN
# ==========================================

if __name__ == "__main__":

    questions = [
        "Tell me about your company",
        "Do you provide robotics training?",
        "I want to learn artificial intelligence",
        "Can you help with my engineering project?",
        "Do you offer internships?",
        "How can I contact you?",
        "What is the weather today?"
    ]

    for question in questions:

        intent, answer = ask_robious(question)

        print("\nVisitor:", question)
        print("Detected intent:", intent)
        print("Robious AI:", answer)
        print("=" * 60)