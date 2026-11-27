# ==========================================
# ROBIOUS AI - EXPANDED KNOWLEDGE BASE
# ==========================================

KNOWLEDGE = {

    # ------------------------------------------
    # COMPANY INTRODUCTION
    # ------------------------------------------

    "company_intro": (
        "Robious Innovations focuses on empowering colleges and "
        "innovating futures through technology and practical education. "
        "Our key areas include Robotics and Automation, Artificial "
        "Intelligence and Machine Learning, Internet of Things, "
        "Embedded Systems, and Skill Development. We support students, "
        "faculty members, colleges, and technical institutions through "
        "training, project assistance, laboratory setup, workshops, "
        "internships, and technology programs."
    ),

    # ------------------------------------------
    # ROBOTICS AND AUTOMATION
    # ------------------------------------------

    "robotics_training": (
        "Robious Innovations focuses on Robotics and Automation. "
        "We provide practical learning opportunities, technical "
        "workshops, and hands-on engineering activities to help "
        "learners understand robotics technologies and automation."
    ),

    # ------------------------------------------
    # ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING
    # ------------------------------------------

    "ai_training": (
        "Robious Innovations works in Artificial Intelligence and "
        "Machine Learning. We help students explore AI technologies, "
        "develop technical knowledge, and gain practical experience "
        "through technology-focused learning and project activities."
    ),

    # ------------------------------------------
    # IOT AND EMBEDDED SYSTEMS
    # ------------------------------------------

    "iot_embedded": (
        "Robious Innovations focuses on Internet of Things and "
        "Embedded Systems. These areas involve connected devices, "
        "electronic systems, hardware, software, and practical "
        "engineering applications."
    ),

    # ------------------------------------------
    # ENGINEERING PROJECT ASSISTANCE
    # ------------------------------------------

    "engineering_projects": (
        "Robious Innovations provides engineering project assistance "
        "for students. We support project selection, design, "
        "development, implementation, testing, documentation, and "
        "presentation. Our goal is to help students gain practical "
        "experience and improve their engineering and problem-solving skills."
    ),

    # ------------------------------------------
    # ROBOTICS LAB SETUP
    # ------------------------------------------

    "lab_setup": (
        "Robious Innovations supports educational institutions in "
        "setting up modern laboratories in Robotics, Artificial "
        "Intelligence, Internet of Things, and Embedded Systems. "
        "We help institutions with lab resources, technology, "
        "hardware, software, and implementation support."
    ),

    # ------------------------------------------
    # TECHNOLOGY WORKSHOPS
    # ------------------------------------------

    "workshops": (
        "Robious Innovations conducts technology workshops covering "
        "Robotics, Artificial Intelligence, Machine Learning, "
        "Internet of Things, Embedded Systems, Programming, and "
        "emerging technologies. These workshops focus on practical "
        "learning and technical skill development."
    ),

    # ------------------------------------------
    # TECHNOLOGY BOOT CAMPS
    # ------------------------------------------

    "bootcamps": (
        "Robious Innovations offers technology boot camps designed "
        "for intensive, short-term learning. These programs focus "
        "on practical skills, hands-on activities, and project-based "
        "learning in technology areas."
    ),

    # ------------------------------------------
    # INTERNSHIP PROGRAMS
    # ------------------------------------------

    "internships": (
        "Robious Innovations offers internship programs that provide "
        "industry-oriented experience, real project exposure, "
        "mentoring, and opportunities to understand current "
        "engineering practices."
    ),

    # ------------------------------------------
    # ON THE JOB TRAINING
    # ------------------------------------------

    "on_job_training": (
        "Robious Innovations provides On-the-Job Training opportunities "
        "focused on industry-oriented experience, practical projects, "
        "mentoring, and exposure to real-world engineering practices."
    ),

    # ------------------------------------------
    # SKILL DEVELOPMENT
    # ------------------------------------------

    "skill_development": (
        "Robious Innovations provides skill development programs to "
        "improve technical skills, analytical thinking, problem-solving, "
        "communication, and career readiness. Our programs focus on "
        "helping learners develop skills relevant to industry."
    ),

    # ------------------------------------------
    # FACULTY DEVELOPMENT PROGRAMS
    # ------------------------------------------

    "faculty_development": (
        "Robious Innovations conducts Faculty Development Programs "
        "focused on emerging technologies, teaching methodologies, "
        "laboratory implementation, curriculum enhancement, and "
        "industry best practices."
    ),

    # ------------------------------------------
    # WHO WE SERVE
    # ------------------------------------------

    "who_we_serve": (
        "Robious Innovations works with Engineering Colleges, "
        "Research Centers, Technical Institutes, faculty members, "
        "and students. We support educational institutions and "
        "learners through technology training, projects, laboratories, "
        "and skill development programs."
    ),

    # ------------------------------------------
    # WHY CHOOSE ROBIOUS
    # ------------------------------------------

    "why_choose": (
        "Robious Innovations focuses on practical hands-on learning, "
        "an industry-experienced team, customized solutions, "
        "end-to-end implementation and support, innovation, research, "
        "and career readiness. We aim to help students and institutions "
        "build technical knowledge and practical capabilities."
    ),

    # ------------------------------------------
    # COMPANY VALUES
    # ------------------------------------------

    "company_values": (
        "Robious Innovations emphasizes Innovation and Research, "
        "Career Readiness, and Entrepreneurship. We aim to encourage "
        "innovation, practical skills, and future-focused learning."
    ),

    # ------------------------------------------
    # CONTACT INFORMATION
    # ------------------------------------------

    "contact": (
        "You can contact Robious Innovations by phone at "
        "plus 91 9446 83 3446, or email info at "
        "robiousinnovations dot com. Our website is "
        "robiousinnovations dot com."
    ),
}


# ==========================================
# ANSWER RETRIEVAL FUNCTION
# ==========================================

def get_answer(intent):

    answer = KNOWLEDGE.get(intent)

    if answer:
        return answer

    return (
        "I'm sorry, I didn't quite understand that. "
        "Could you please ask me another way?"
    )