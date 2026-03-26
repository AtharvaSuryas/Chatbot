"""
Configuration file for Institute Chatbot responses.
This file contains all the response data that can be easily modified.

IMPORTANT: All responses are deterministic (single strings, not lists) to ensure:
1. Predictable behavior - same input always produces same output
2. Testability - reliable unit testing and debugging
3. Transparency - users can trust consistent responses
4. Explainability - easier to understand decision-making
5. Professional standards - meets requirements for rule-based AI systems

Rule-based systems MUST be deterministic because:
- They rely on explicit logic rather than probabilistic models
- Consistency builds user trust and system reliability
- Debugging requires predictable behavior
- Educational value depends on understandable outcomes
"""

# Response configurations - DETERMINISTIC (single response per rule)
# Each rule maps to exactly one response for predictable behavior
RESPONSES = {
    "timings": "The institute is open from 9 AM to 5 PM, Monday to Friday.",
    "fees": "The tuition fees are $500 per month, plus additional costs for materials.",
    "admissions": "Admissions are open for the upcoming semester. Please apply online or visit the office.",
    "courses": "We offer courses in Computer Science, Engineering, Business, and Arts.",
    "contact_number": "Our contact number is 123-456-7890.",
    "email": "Our email ID is info@institute.com.",
    "address": "We are located at 123 Main Street, Cityville, State 12345.",
    "hostel": "Yes, we provide hostel facilities for both boys and girls with modern amenities.",
    "library_timing": "The library is open from 8 AM to 8 PM daily.",
    "placement": "We offer placement assistance through career counseling, resume building, and job fairs.",
    "scholarships": "Scholarships are available based on academic merit, sports achievements, and financial need.",
    "online_classes": "Yes, we offer online classes for distance learning and flexible schedules.",
    "exam_schedule": "Exam schedules are posted on the website and notice boards. Check regularly for updates.",
    "website": "Visit our website at www.institute.edu for more information and resources."
}

# Keyword mappings for each response type
KEYWORDS = {
    "timings": ['timings', 'timing', 'hours', 'open', 'operating', 'schedule', 'when', 'time'],
    "fees": ['fees', 'fee', 'cost', 'tuition', 'price', 'payment', 'pay'],
    "admissions": ['admissions', 'admission', 'enroll', 'apply', 'join', 'register'],
    "courses": ['courses', 'course', 'subjects', 'program', 'curriculum', 'study'],
    "contact_number": ['contact number', 'phone number', 'phone', 'call', 'telephone', 'number'],
    "email": ['email', 'email id', 'mail', 'e-mail', 'contact email'],
    "address": ['address', 'location', 'where', 'place', 'directions', 'find'],
    "hostel": ['hostel', 'accommodation', 'residence', 'stay', 'housing', 'dormitory'],
    "library_timing": ['library timing', 'library timings', 'library hours', 'library open'],
    "placement": ['placement', 'job', 'career', 'assistance', 'employment', 'recruitment'],
    "scholarships": ['scholarship', 'financial aid', 'grant', 'award', 'funding'],
    "online_classes": ['online class', 'online classes', 'online learning'],
    "exam_schedule": ['exam schedule', 'exam date', 'exam time', 'exam timetable', 'exam calendar'],
    "website": ['website', 'site', 'web', 'online', 'internet']
}

# Help response
HELP_RESPONSE = ("I can help you with information about our institute! You can ask about:\n"
                "• Timings and operating hours\n"
                "• Fees and tuition costs\n"
                "• Admissions and enrollment\n"
                "• Courses and programs offered\n"
                "• Contact information (phone/email)\n"
                "• Address and location\n"
                "• Hostel facilities\n"
                "• Library hours\n"
                "• Placement assistance\n"
                "• Scholarships and financial aid\n"
                "• Online classes\n"
                "• Exam schedules\n"
                "• Website information")

# Fallback response
FALLBACK_RESPONSE = ("I'm sorry, I don't understand that query. Try asking about 'help' to see available topics, "
                    "or ask about timings, fees, admissions, courses, contact information, etc.")

# Synonym dictionary for enhanced keyword matching
# Maps related words to canonical keywords for better FAQ matching
SYNONYMS = {
    # Fees and payment synonyms
    "tuition": "fees",
    "cost": "fees",
    "price": "fees",
    "charge": "fees",
    "amount": "fees",
    "pay": "fees",
    "payment": "fees",
    "billing": "fees",

    # Timing synonyms
    "schedule": "timings",
    "hours": "timings",
    "time": "timings",
    "open": "timings",
    "operating": "timings",

    # Admission synonyms
    "enroll": "admissions",
    "enrollment": "admissions",
    "apply": "admissions",
    "application": "admissions",
    "join": "admissions",
    "register": "admissions",
    "registration": "admissions",

    # Course synonyms
    "subject": "courses",
    "program": "courses",
    "curriculum": "courses",
    "study": "courses",
    "class": "courses",

    # Contact synonyms
    "phone": "contact_number",
    "telephone": "contact_number",
    "call": "contact_number",
    "number": "contact_number",

    # Email synonyms
    "mail": "email",
    "e-mail": "email",

    # Address synonyms
    "location": "address",
    "place": "address",
    "where": "address",
    "directions": "address",
    "find": "address",

    # Hostel synonyms
    "accommodation": "hostel",
    "residence": "hostel",
    "stay": "hostel",
    "housing": "hostel",
    "dormitory": "hostel",
    "dorm": "hostel",

    # Library synonyms
    "books": "library_timing",

    # Placement synonyms
    "job": "placement",
    "career": "placement",
    "employment": "placement",
    "recruitment": "placement",

    # Scholarship synonyms
    "financial_aid": "scholarships",
    "grant": "scholarships",
    "award": "scholarships",
    "funding": "scholarships",

    # Online class synonyms
    "online_learning": "online_classes",
    "distance": "online_classes",
    "remote": "online_classes",
    "virtual": "online_classes",

    # Exam synonyms
    "test": "exam_schedule",
    "examination": "exam_schedule",
    "assessment": "exam_schedule",
    "timetable": "exam_schedule",
    "calendar": "exam_schedule",

    # Website synonyms
    "site": "website",
    "web": "website",
    "portal": "website",
    "online": "website",
    "internet": "website"
}

# Logging configuration
LOGGING_CONFIG = {
    'level': 'INFO',
    'format': '%(asctime)s - %(levelname)s - %(message)s',
    'filename': 'chatbot.log'
}
