import requests

BASE_URL = "http://127.0.0.1:8000"


# Test Case 1: GET home route
response = requests.get(BASE_URL + "/")

print("Status code:", response.status_code)
print("Response:", response.json())


# Test Case 2: GET all students
response = requests.get(BASE_URL + "/students")

print("\nGET /students")
print("Status code:", response.status_code)
print("Response:", response.json())


# Test Case 3: POST new student
new_student = {
    "id": 13,
    "name": "Arjun",
    "city": "Delhi"
}

response = requests.post(
    BASE_URL + "/students",
    json=new_student
)

print("\nPOST /students")
print("Status code:", response.status_code)
print("Response:", response.json())


# Test Case 4: PUT update student
updated_student = {
    "name": "Arjun Sharma",
    "city": "Mumbai"
}

response = requests.put(
    BASE_URL + "/students/13",
    json=updated_student
)

print("\nPUT /students/13")
print("Status code:", response.status_code)
print("Response:", response.json())


# Test Case 5: DELETE student
response = requests.delete(
    BASE_URL + "/students/13"
)

print("\nDELETE /students/13")
print("Status code:", response.status_code)
print("Response:", response.json())