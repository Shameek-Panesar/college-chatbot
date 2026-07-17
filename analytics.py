from database import (
    get_total_students,
    get_admissions_today,
    get_admissions_this_week,
    get_students_by_course,
    get_average_percentage,
    get_students_above_percentage
)


def get_total_admissions():

    return {
        "total_admissions": get_total_students()
    }

def get_today_admissions():

    return {
        "today_admissions": get_admissions_today()
    }

def get_weekly_admissions():

    return {
        "weekly_admissions": get_admissions_this_week()
    }

def get_course_distribution():

    courses = get_students_by_course()

    return {
        "course_distribution": courses
    }

def get_course_percentage(course):

    courses = get_students_by_course()

    total = get_total_students()

    if total == 0:

        return {
            "course": course,
            "percentage": 0
        }

    for item in courses:

        if item["course"].lower() == course.lower():

            percentage = round(
                (item["total"] / total) * 100,
                2
            )

            return {
                "course": item["course"],
                "students": item["total"],
                "percentage": percentage
            }

    return {
        "course": course,
        "students": 0,
        "percentage": 0
    }

def get_most_popular_course():

    courses = get_students_by_course()

    if len(courses) == 0:

        return {
            "course": None,
            "students": 0
        }

    return {
        "course": courses[0]["course"],
        "students": courses[0]["total"]
    }

def get_average_student_percentage():

    return {
        "average_percentage":
        get_average_percentage()
    }

def get_students_above(percent):

    students = get_students_above_percentage(percent)

    return {
        "count": len(students),
        "students": students
    }


def get_analytics_summary():

    return {

        "total_admissions":
            get_total_students(),

        "today_admissions":
            get_admissions_today(),

        "weekly_admissions":
            get_admissions_this_week(),

        "most_popular_course":
            get_most_popular_course(),

        "average_percentage":
            get_average_percentage()
    }