# ==========================================
# ROBIOUS AI - NATURAL RESPONSE ENGINE
# ==========================================

import random


def get_response(text):
    text = text.lower().strip()

    # -------- GREETINGS --------
    if any(word in text for word in [
        "hello", "hi", "hey", "good morning",
        "good afternoon", "good evening", "how are you"
    ]):
        responses = [
            "Hello! Welcome to Robious Innovations. How may I assist you today?",
            "Hi there! Welcome to Robious Innovations. What would you like to know?",
            "Good to see you! I'm Robious AI. How can I help you today?"
        ]
        return random.choice(responses)

    # -------- GOODBYE --------
    elif any(word in text for word in [
        "bye", "goodbye", "see you", "thank you", "thanks"
    ]):
        responses = [
            "Thank you for visiting Robious Innovations. Have a wonderful day!",
            "It was a pleasure assisting you. Have a great day!",
            "Thank you for your time. We hope to see you again!"
        ]
        return random.choice(responses)

    # -------- COMPANY INTRODUCTION --------
    elif any(word in text for word in [
        "about robious", "about your company",
        "your company", "what is robious",
        "company", "who are you"
    ]):
        return (
            "Robious Innovations works in Robotics and Automation, "
            "Artificial Intelligence, Machine Learning, Internet of Things, "
            "Embedded Systems, and Skill Development. "
            "We also support students and institutions through training, "
            "projects, workshops, and laboratory solutions."
        )

    # -------- SERVICES --------
    elif any(word in text for word in [
        "services", "what do you do",
        "what do you offer", "service"
    ]):
        return (
            "We offer several services, including Robotics Lab Setup, "
            "Engineering Project Assistance, Technology Workshops, "
            "Internship Programs, Skill Development, Technology Boot Camps, "
            "and Faculty Development Programs. "
            "Which of these would you like to know more about?"
        )

    # -------- TRAINING --------
    elif any(word in text for word in [
        "training", "course", "courses",
        "learn", "workshop", "boot camp", "bootcamp"
    ]):
        return (
            "We provide hands-on technology training in Robotics, "
            "Artificial Intelligence, Machine Learning, IoT, Embedded Systems, "
            "Programming, and other emerging technologies. "
            "Our programs focus on practical learning and skill development."
        )

    # -------- ROBOTICS --------
    elif any(word in text for word in [
        "robotics", "robot", "automation"
    ]):
        return (
            "Robotics is one of our key focus areas. "
            "We support Robotics Lab Setup, engineering projects, "
            "and hands-on training in Robotics and Automation."
        )

    # -------- AI AND MACHINE LEARNING --------
    elif any(word in text for word in [
        "artificial intelligence", "machine learning",
        "deep learning", " ai "
    ]) or text == "ai":
        return (
            "We provide learning programs, workshops, and project assistance "
            "in Artificial Intelligence and Machine Learning. "
            "These programs help students gain practical experience "
            "with modern AI technologies."
        )

    # -------- IOT AND EMBEDDED SYSTEMS --------
    elif any(word in text for word in [
        "iot", "internet of things",
        "embedded systems", "embedded"
    ]):
        return (
            "We work in Internet of Things and Embedded Systems "
            "through training, workshops, laboratory setup, "
            "and engineering project support."
        )

    # -------- INTERNSHIPS --------
    elif any(word in text for word in [
        "internship", "intern", "internships"
    ]):
        return (
            "Yes, we have internship programs focused on industry-oriented "
            "learning, real-world project experience, technical mentoring, "
            "and practical engineering skills."
        )

    # -------- ENGINEERING PROJECTS --------
    elif any(word in text for word in [
        "engineering project", "project assistance",
        "final year project", "projects"
    ]):
        return (
            "We assist engineering projects from project selection "
            "and design to development, implementation, testing, "
            "documentation, and presentation."
        )

    # -------- LAB SETUP --------
    elif any(word in text for word in [
        "lab setup", "laboratory", "robotics lab"
    ]):
        return (
            "We help institutions set up modern laboratories "
            "in Robotics, Artificial Intelligence, IoT, and Embedded Systems, "
            "including hardware, software, and learning resources."
        )

    # -------- FACULTY DEVELOPMENT --------
    elif any(word in text for word in [
        "faculty", "teachers", "faculty development"
    ]):
        return (
            "Our Faculty Development Programs focus on emerging technologies, "
            "teaching methods, laboratory implementation, curriculum "
            "enhancement, and industry-relevant practices."
        )

    # -------- SKILL DEVELOPMENT --------
    elif any(word in text for word in [
        "skill development", "skills", "career", "employability"
    ]):
        return (
            "Our skill development programs focus on technical knowledge, "
            "analytical thinking, problem-solving, communication, "
            "and industry-relevant skills."
        )

    # -------- WHY ROBIOUS --------
    elif any(word in text for word in [
        "why robious", "why choose", "advantages"
    ]):
        return (
            "Robious Innovations focuses on hands-on learning, "
            "customized solutions, industry experience, end-to-end support, "
            "innovation, research, and career readiness."
        )

    # -------- CONTACT --------
    elif any(word in text for word in [
        "contact", "phone number", "telephone",
        "email", "website", "address", "location"
    ]):
        return (
            "You can contact Robious Innovations at "
            "info at robiousinnovations dot com. "
            "Our website is robiousinnovations dot com, "
            "and we are located in Kerala, India."
        )

    # -------- DEFAULT --------
    else:
        responses = [
            "That's an interesting question. I don't have that information available right now, but our team can help you with it.",
            "I can help you with information about Robious Innovations, our services, training programs, projects, and technology areas.",
            "I'm still learning about that topic. Would you like to know about our Robotics, AI, training, internships, or engineering projects?"
        ]
        return random.choice(responses)