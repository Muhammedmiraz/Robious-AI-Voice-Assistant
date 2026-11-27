# ==========================================
# ROBIOUS AI - KNOWLEDGE BASE
# ==========================================

KNOWLEDGE = {

    "company_intro": (
        "Robious Innovations focuses on robotics and automation, "
        "artificial intelligence, machine learning, IoT, and embedded systems. "
        "We provide technology training, project assistance, workshops, "
        "internships, and skill development programs."
        ),

    "robotics_training": (
        "Robious Innovations provides robotics and automation learning "
        "opportunities with practical, hands-on engineering activities."
        ),

    "ai_training": (
        "We focus on Artificial Intelligence and Machine Learning, "
        "helping learners explore modern AI technologies and develop "
        "technical skills."
        ),

    "engineering_projects": (
        "We assist students with engineering projects through project "
        "selection, design, development, implementation, testing, "
        "documentation, and presentation."
        ),

    "internships": (
        "Robious Innovations offers internship programs designed to provide "
        "industry-oriented experience, mentoring, real project exposure, "
        "and practical engineering skills."
        ),

    "lab_setup": (
        "We support educational institutions with laboratory setup in areas "
        "such as Robotics, Artificial Intelligence, IoT, and Embedded Systems."
        ),

    "workshops": (
        "We conduct technology workshops and boot camps focused on emerging "
        "technologies and practical learning."
        ),

    "contact": (
        "You can contact Robious Innovations by phone at "
        "plus 91 9446 83 3446, or email info at robiousinnovations dot com. "
        "You can also visit our website at robiousinnovations dot com."
        ),
}


def get_answer(intent):

    answer = KNOWLEDGE.get(intent)

    if answer:
        return answer

    return (
        "I'm sorry, I didn't quite understand that. "
        "Could you please ask me another way?"
    )