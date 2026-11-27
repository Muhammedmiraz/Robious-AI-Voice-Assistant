# ==========================================
# ROBIOUS AI - EXPANDED INTENT ENGINE
# ==========================================

def understand_intent(text):

    text = text.lower().strip()

    # --------------------------
    # CONTACT
    # --------------------------
    contact_keywords = [
        "contact",
        "phone",
        "email",
        "address",
        "location",
        "reach you",
        "get in touch"
    ]

    if any(word in text for word in contact_keywords):
        return "contact"

    # --------------------------
    # LAB SETUP
    # --------------------------
    lab_keywords = [
        "lab setup",
        "robotics lab",
        "laboratory",
        "lab",
        "setup a lab"
    ]

    if any(word in text for word in lab_keywords):
        return "lab_setup"

    # --------------------------
    # ENGINEERING PROJECTS
    # --------------------------
    project_keywords = [
        "engineering project",
        "final year project",
        "final year",
        "project assistance",
        "project help",
        "help with my project",
        "build a project",
        "student project",
        "projects"
    ]

    if any(word in text for word in project_keywords):
        return "engineering_projects"

    # --------------------------
    # INTERNSHIPS
    # --------------------------
    internship_keywords = [
        "internship",
        "intern",
        "training placement"
    ]

    if any(word in text for word in internship_keywords):
        return "internships"

    # --------------------------
    # ON-THE-JOB TRAINING
    # --------------------------
    on_job_keywords = [
        "on the job training",
        "on-the-job training",
        "job training",
        "workplace training"
    ]

    if any(word in text for word in on_job_keywords):
        return "on_job_training"

    # --------------------------
    # FACULTY DEVELOPMENT
    # --------------------------
    faculty_keywords = [
        "faculty development",
        "faculty training",
        "training for faculty",
        "teacher training",
        "faculty program"
    ]

    if any(word in text for word in faculty_keywords):
        return "faculty_development"

    # --------------------------
    # WHO WE SERVE
    # --------------------------
    audience_keywords = [
        "who do you work with",
        "who do you serve",
        "who are your clients",
        "who can join",
        "who can participate",
        "who are your target audience",
        "who is your program for"
    ]

    if any(word in text for word in audience_keywords):
        return "who_we_serve"

    # --------------------------
    # WHY CHOOSE ROBIOUS
    # --------------------------
    why_choose_keywords = [
        "why choose robious",
        "why should we choose robious",
        "why choose you",
        "why should we choose you",
        "what makes you different",
        "your advantages",
        "your strengths",
        "benefits of robious"
    ]

    if any(word in text for word in why_choose_keywords):
        return "why_choose"

    # --------------------------
    # COMPANY VALUES
    # --------------------------
    values_keywords = [
        "company values",
        "your values",
        "your vision",
        "your mission",
        "core values",
        "what do you believe in"
    ]

    if any(word in text for word in values_keywords):
        return "company_values"

    # --------------------------
    # IOT AND EMBEDDED SYSTEMS
    # --------------------------
    iot_keywords = [
        "iot",
        "internet of things",
        "embedded systems",
        "embedded system",
        "iot training",
        "iot workshop",
        "connected devices"
    ]

    if any(word in text for word in iot_keywords):
        return "iot_embedded"

    # --------------------------
    # AI / MACHINE LEARNING
    # --------------------------
    ai_keywords = [
        "artificial intelligence",
        "machine learning",
        "deep learning",
        "learn ai",
        "ai training",
        "ai course",
        "teach ai"
    ]

    if any(word in text for word in ai_keywords):
        return "ai_training"

    # --------------------------
    # TECHNOLOGY BOOT CAMPS
    # --------------------------
    bootcamp_keywords = [
        "bootcamp",
        "boot camp",
        "technology bootcamp",
        "technology boot camp"
    ]

    if any(word in text for word in bootcamp_keywords):
        return "bootcamps"

    # --------------------------
    # WORKSHOPS
    # --------------------------
    workshop_keywords = [
        "workshop",
        "workshops"
    ]

    if any(word in text for word in workshop_keywords):
        return "workshops"

    # --------------------------
    # ROBOTICS
    # --------------------------
    robotics_keywords = [
        "robotics",
        "robot",
        "automation",
        "robot training"
    ]

    if any(word in text for word in robotics_keywords):
        return "robotics_training"

    # --------------------------
    # COMPANY INTRO
    # --------------------------
    company_keywords = [
        "about robious",
        "about your company",
        "your company",
        "who are you",
        "what is robious",
        "tell me about",
        "what do you do",
        "what services do you offer",
        "what services",
        "your services",
        "what can you do",
        "programs you offer",
        "programs do you have"
    ]

    if any(word in text for word in company_keywords):
        return "company_intro"

    return "unknown"


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    test_questions = [
        "Tell me about your company",
        "Do you teach robotics?",
        "I want to learn artificial intelligence",
        "Can you help with my engineering project?",
        "Can you help with my final year project?",
        "What services do you offer?",
        "Do you provide internships?",
        "I need a robotics lab",
        "How can I contact you?",
        "Do you provide IoT training?",
        "What is on-the-job training?",
        "Do you provide faculty development programs?",
        "Who do you work with?",
        "Why should we choose Robious?",
        "What are your company values?",
        "Do you offer boot camps?",
        "What is the weather today?"
    ]

    for question in test_questions:

        result = understand_intent(question)

        print("Visitor:", question)
        print("Intent:", result)
        print("-" * 50)