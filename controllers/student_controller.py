students = {
    1: {
        "id": 1,
        "name": "Rahul Patel",
        "email": "rahul@example.com",
        "course": "B.Tech Computer Engineering",
        "semester": 5
    },
    2: {
        "id": 2,
        "name": "Amit Shah",
        "email": "amit@example.com",
        "course": "BCA",
        "semester": 3
    },
    3: {
        "id": 3,
        "name": "Priya Patel",
        "email": "priya@example.com",
        "course": "MCA",
        "semester": 2
    },
    4: {
        "id": 4,
        "name": "Karan Joshi",
        "email": "karan@example.com",
        "course": "B.Tech IT",
        "semester": 4
    },
    5: {
        "id": 5,
        "name": "Neha Desai",
        "email": "neha@example.com",
        "course": "BCA",
        "semester": 6
    }
}

def create_student(student):
    new_id = max(students.keys(), default=0) + 1

    student_data = student.model_dump()
    student_data["id"] = new_id

    students[new_id] = student_data
    return student_data


def get_all_students():
    return list(students.values())


def get_student_by_id(student_id):
    return students.get(student_id)


def update_student(student_id, student):
    if student_id not in students:
        return None

    student_data = student.model_dump()
    student_data["id"] = student_id

    students[student_id] = student_data
    return student_data


def delete_student(student_id):
    if student_id not in students:
        return False

    del students[student_id]
    return True