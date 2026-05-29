from app.db.firestore import db


def calculate_percentage(marks: int):
    return (marks / 500) * 100


def save_student(student_data):

    try:

        db.collection("students").document(
            str(student_data["id"])
        ).set(student_data)

        return student_data

    except Exception as e:
        raise Exception(f"Database Error: {str(e)}")


def get_all_students():

    try:

        students = []

        docs = db.collection("students").stream()

        for doc in docs:
            students.append(doc.to_dict())

        return students

    except Exception as e:
        raise Exception(f"Database Error: {str(e)}")