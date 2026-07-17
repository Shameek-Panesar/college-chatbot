from rapidfuzz import fuzz


ADMISSION_KEYWORDS = [

    "take admission",
    "want admission",
    "need admission",
    "apply",
    "apply now",
    "application",
    "application form",
    "admission form",
    "admission process",
    "register me",
    "register for admission",
    "enroll me",
    "join college",
    "admit me"

]

ANALYTICS_KEYWORDS = [

    
    "how many",
    "total admissions",
    "total students",
    "analytics",
    "statistics",
    "dashboard",
    "distribution",
    "trend",
    "highest admission",
    "most popular",
    "average percentage",
    "weekly admissions",
    "monthly admissions",
    "course distribution"

]


def keyword_match(text, keywords):

    text = text.lower().strip()

    for keyword in keywords:

        if keyword in text:
            return True

    words = text.split()

    for word in words:

        for keyword in keywords:

            if " " in keyword:
                continue

            if fuzz.ratio(word, keyword) >= 85:
                return True

    return False


def get_intent(user_input):

    text = user_input.lower()

    if keyword_match(text, ANALYTICS_KEYWORDS):

        return "analytics"


    if keyword_match(text, ADMISSION_KEYWORDS):

        return "admission"
    
    return "college"