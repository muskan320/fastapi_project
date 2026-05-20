from fastapi import FastAPI

# Create FastAPI app
app = FastAPI()


# Global students list
students = [
    {"id": 1, "name": "Nikita", "city": "Sundernagar"},
    {"id": 2, "name": "Saurabh", "city": "Solan"},
    {"id": 3, "name": "Rahul", "city": "Shimla"},
    {"id": 4, "name": "Priya", "city": "Mandi"},
    {"id": 5, "name": "Aman", "city": "Kullu"},
    {"id": 6, "name": "Neha", "city": "Chandigarh"},
    {"id": 7, "name": "Rohit", "city": "Bilaspur"},
    {"id": 8, "name": "Anjali", "city": "Hamirpur"},
    {"id": 9, "name": "Vikas", "city": "Kangra"},
    {"id": 10, "name": "Pooja", "city": "Una"},
    {"id": 11, "name": "Deepak", "city": "Manali"},
    {"id": 12, "name": "Simran", "city": "Palampur"},
]


# Home route
@app.get("/")
def home():
    return {"message": "Welcome to my first API"}


# GET all students
@app.get("/students")
def get_students():
    return {
        "total": len(students),
        "students": students
    }


# POST - create new student
@app.post("/students")
def create_student(student: dict):

    students.append(student)

    return {
        "message": "A new student was created",
        "student": student
    }


# PUT - update student
@app.put("/students/{student_id}")
def update_student(student_id: int, updated_data: dict):

    for student in students:

        if student["id"] == student_id:

            student.update(updated_data)

            return {
                "message": "Student updated",
                "student": student
            }

    return {"message": "Student not found"}


# DELETE - delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):

    for student in students:

        if student["id"] == student_id:

            students.remove(student)

            return {
                "message": "Student deleted",
                "student": student
            }

    return {"message": "Student not found"}