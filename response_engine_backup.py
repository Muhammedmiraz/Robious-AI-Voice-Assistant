# ==========================================
# ROBIOUS AI - RESPONSE ENGINE
# ==========================================

def get_response(text):
    text = text.lower().strip()

    # ---------------- GREETINGS ----------------
    if any(word in text for word in [
        "hello", "hi", "hey", "good morning",
        "good afternoon", "good evening", "how are you"
    ]):
        return (
            "Hello! Welcome to Robious Innovations. "
            "I'm happy to assist you. What would you like to know?"
        )

    # ---------------- GOODBYE ----------------
    elif any(word in text for word in [
        "bye", "goodbye", "see you", "thank you"
    ]):
        return (
            "Thank you for visiting Robious Innovations. "
            "Have a wonderful day!"
        )

    # ---------------- CONTACT ----------------
    elif any(word in text for word in [
        "contact", "phone number", "telephone", "email",
        "website", "address", "location"
    ]):
        return (
            "You can contact Robious Innovations by phone at "
            "nine four four six, eight three, three three four six. "
            "Our email is info at robiousinnovations dot com, "
            "and our website is robiousinnovations dot com. "
            "We are located in Kerala."
        )

    # ---------------- COMPANY INTRODUCTION ----------------
    elif any(word in text for word in [
        "about robious", "about your company", "your company",
        "what is robious", "company", "who are you"
    ]):
        return (
            "Robious Innovations focuses on Robotics and Automation, "
            "Artificial Intelligence and Machine Learning, "
            "Internet of Things, Embedded Systems, and Skill Development."
        )

    # ---------------- SERVICES ----------------
    elif any(word in text for word in [
        "services", "what do you do", "what do you offer",
        "service"
    ]):
        return (
            "Our services include Robotics Lab Setup, Engineering "
            "Project Assistance, Technology Workshops, Internship "
            "Programs, Skill Development Programs, Technology Boot Camps, "
            "and Faculty Development Programs."
        )

    # ---------------- TRAINING ----------------
    elif any(word in text for word in [
        "training", "course", "courses", "learn",
        "workshop", "workshops", "boot camp", "bootcamp"
    ]):
        return (
            "We offer skill development programs and technology training "
            "in Robotics, Artificial Intelligence, Machine Learning, "
            "Internet of Things, Embedded Systems, Programming, "
            "and emerging technologies."
        )

    # ---------------- ROBOTICS ----------------
    elif any(word in text for word in [
        "robotics", "robot", "automation"
    ]):
        return (
            "We provide Robotics Lab Setup, engineering project assistance, "
            "and hands-on workshops in Robotics and Automation."
        )

    # ---------------- AI AND ML ----------------
    elif any(word in text for word in [
        "artificial intelligence", "machine learning",
        "deep learning"
    ]) or text == "ai":
        return (
            "Robious Innovations provides workshops, skill development, "
            "and engineering project assistance related to Artificial "
            "Intelligence and Machine Learning."
        )

    # ---------------- IOT AND EMBEDDED ----------------
    elif any(word in text for word in [
        "iot", "internet of things", "embedded systems", "embedded"
    ]):
        return (
            "We work with Internet of Things and Embedded Systems "
            "through workshops, lab setup, training, and engineering projects."
        )

    # ---------------- INTERNSHIPS ----------------
    elif any(word in text for word in [
        "internship", "intern", "internships"
    ]):
        return (
            "Our internship programs provide industry-oriented learning, "
            "real-world project experience, technical mentoring, "
            "and exposure to engineering practices."
        )

    # ---------------- ENGINEERING PROJECTS ----------------
    elif any(word in text for word in [
        "engineering project", "project assistance",
        "final year project", "projects"
    ]):
        return (
            "We assist with engineering projects, including project selection, "
            "design, development, implementation, testing, documentation, "
            "and presentation."
        )

    # ---------------- LAB SETUP ----------------
    elif any(word in text for word in [
        "lab setup", "laboratory", "robotics lab"
    ]):
        return (
            "We help set up modern Robotics, Artificial Intelligence, "
            "Internet of Things, and Embedded Systems laboratories "
            "with hardware, software, and learning resources."
        )

    # ---------------- FACULTY DEVELOPMENT ----------------
    elif any(word in text for word in [
        "faculty", "teachers", "faculty development"
    ]):
        return (
            "We offer Faculty Development Programs covering emerging "
            "technologies, teaching methods, laboratory implementation, "
            "curriculum enhancement, and industry best practices."
        )

    # ---------------- SKILL DEVELOPMENT ----------------
    elif any(word in text for word in [
        "skill development", "skills", "career", "employability"
    ]):
        return (
            "Our Skill Development Programs focus on technical skills, "
            "analytical thinking, problem-solving, communication, "
            "and industry-relevant knowledge."
        )

    # ---------------- WHY ROBIOUS ----------------
    elif any(word in text for word in [
        "why robious", "why choose", "advantage", "advantages"
    ]):
        return (
            "Robious Innovations offers an industry-experienced team, "
            "hands-on learning, customized solutions, end-to-end support, "
            "and a focus on innovation, research, and employability."
        )

    # ---------------- UNKNOWN QUESTION ----------------
    else:
        return (
            "I'm sorry, I don't have information about that yet. "
            "You can contact our team for further assistance."
        )