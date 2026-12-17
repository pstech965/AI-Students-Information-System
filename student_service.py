# import json
# from pathlib import Path

# JSON_FILE = Path(__file__).parent / "students.json"


# def load_students():
#     with open(JSON_FILE, "r", encoding="utf-8") as file:
#         return json.load(file)


# def find_student(name=None, roll_no=None):
#     students = load_students()

#     for student in students:
#         student_name = student.get("name", "").strip().lower()
#         student_roll = str(student.get("roll_no", "")).strip()

#         name_match = name is not None and student_name == name.strip().lower()

#         roll_match = roll_no is not None and student_roll == str(roll_no).strip()

#         # If both values are provided, both must match.
#         if name and roll_no:
#             if name_match and roll_match:
#                 return student

#         elif name and name_match:
#             return student

#         elif roll_no and roll_match:
#             return student

#     return None

#*** Upgraded find_student for searching only just name or title name 
# def find_student(name=None, roll_no=None):
#     students = load_students()
#     matching_students = []

#     for student in students:
#         student_name = student.get("name", "").strip().lower()
#         student_roll = str(student.get("roll_no", "")).strip()

#         name_match = (
#             name is not None
#             and name.strip().lower() in student_name
#         )

#         roll_match = (
#             roll_no is not None
#             and roll_no.strip() == student_roll
#         )

#         if name and roll_no:
#             if name_match and roll_match:
#                 matching_students.append(student)

#         elif name and name_match:
#             matching_students.append(student)

#         elif roll_no and roll_match:
#             matching_students.append(student)

#     return matching_students



import json
import re
from pathlib import Path

JSON_FILE = Path(__file__).parent / "students.json"


def load_students():
    with open(JSON_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def find_student(name=None, roll_no=None):
    students = load_students()
    matching_students = []

    for student in students:
        student_name = student.get("name", "").strip().lower()
        student_roll = str(student.get("roll_no", "")).strip()

        name_match = (
            name is not None
            and name.strip().lower() in student_name
        )

        roll_match = (
            roll_no is not None
            and str(roll_no).strip() == student_roll
        )

        if name and roll_no:
            if name_match and roll_match:
                matching_students.append(student)
        elif name and name_match:
            matching_students.append(student)
        elif roll_no and roll_match:
            matching_students.append(student)

    return matching_students


def find_student_in_question(question):
    students = load_students()
    question_lower = question.lower()

    for student in students:
        student_name = student.get("name", "").lower()
        roll_no = str(student.get("roll_no", ""))

        if student_name in question_lower:
            return student

        # if roll_no and __import__("re").search(
        #     rf"\b{__import__('re').escape(roll_no)}\b",
        #     question_lower
        # ):
        #     return student
        if roll_no and re.search(
            rf"\b{re.escape(roll_no)}\b",
            question_lower
        ):
             return student

    return None


def get_requested_field(question):
    question = question.lower()

    field_aliases = {
        "name": ["name", "who is"],
        "roll_no": ["roll number", "roll no", "roll"],
        "course": ["course", "studying", "study"],
        "college": ["college", "institute", "university"],
        "city": ["city", "location"],
        "email": ["email", "email address"],
        "year": ["year", "academic year", "which year"]
    }

    for field, keywords in field_aliases.items():
        if any(keyword in question for keyword in keywords):
            return field

    return None
