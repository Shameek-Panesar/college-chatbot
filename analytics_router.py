import re

from analytics import (
    get_total_admissions,
    get_today_admissions,
    get_weekly_admissions,
    get_course_distribution,
    get_course_percentage,
    get_most_popular_course,
    get_average_student_percentage,
    get_students_above,
    get_analytics_summary
)


def analytics_router(user_input):
    """
    Determines which analytics function should be called
    based on the user's question.
    """

    text = user_input.lower()

    if (
        "how many students" in text
        or "total students" in text
        or "currently registered" in text
        or "total admissions" in text
    ):
        return get_total_admissions()

    elif (
        "today" in text
        and "admission" in text
    ):
        return get_today_admissions()

    elif (
        "this week" in text
        or "weekly" in text
    ):
        return get_weekly_admissions()

    elif (
        "distribution" in text
        or "course wise" in text
        or "course distribution" in text
    ):
        return get_course_distribution()

    elif (
        "most popular" in text
        or "highest admission" in text
        or "highest registrations" in text
        or "highest enrolled" in text
    ):
        return get_most_popular_course()

    elif (
        "average percentage" in text
        or "average marks" in text
        or "average score" in text
    ):
        return get_average_student_percentage()

    elif (
        "above" in text
        and "%" in text
    ):

        match = re.search(r'(\d+)', text)

        if match:

            percentage = int(match.group(1))

            return get_students_above(percentage)

    elif (
        "percentage" in text
        or "percent" in text
    ):

        courses = [
            "cse",
            "aiml",
            "ai",
            "it",
            "ece",
            "eee",
            "civil",
            "mechanical",
            "mba",
            "bba",
            "bca"
        ]

        for course in courses:

            if course in text:

                return get_course_percentage(course)

    elif (
        "summary" in text
        or "dashboard" in text
        or "analytics" in text
    ):
        return get_analytics_summary()

    return None