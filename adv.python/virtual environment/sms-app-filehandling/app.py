#creating student management system using file handling
import json
import os
#create a file 
FILE_NAME = "students.json"
#functions
#creating functions 
def add_student():
    students = load_data()
    
    sid = input("Enter student ID: ")
    if any(s['id'] ==sid for s in students):
        print("Student ID already exists. Please use a unique ID.")
        return
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    grade= input("Enter student grade: ")
    students.append({
            
            "id": sid,
            "name": name,
            "age": age,
            "grade": grade
        })
    
    save_data(students)
    print("Student added successfully!")

def view_students():
    students = load_data()
    if not students:
        print("No students found.")
    else:
         for s in students:
            print(s)
def search_student():
    search_id = input("Enter student ID to search: ")
    students = load_data()
    found = False
    for s in students:
        if s['id'] == search_id:
            print(s)
            found = True
    if not found:
        print("Student not found.")
def update_student():
    update_id = input("Enter student ID to update: ")
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r') as file:
            students = json.load(file)
            for i, student in enumerate(students):
                if student['id'] == update_id:
                    student['name'] = input("Enter new name: ")
                    student['age'] = input("Enter new age: ")
                    student['grade'] = input("Enter new grade: ")
                    students[i] = student
                    with open(FILE_NAME, 'w') as file:
                        json.dump(students, file, indent=4)
                    print("Student updated successfully!")
                    break
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r') as file:
            students = json.load(file)
            return students
    return []
def save_data(students):
    with open(FILE_NAME, 'w') as file:
        json.dump(students, file, indent=4)
def delete_student():
    delete_id = input("Enter student ID to delete: ")
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r') as file:
            students = json.load(file)
            for i, student in enumerate(students):
                if student['id'] == delete_id:
                    del students[i]
                    with open(FILE_NAME, 'w') as file:
                        json.dump(students, file, indent=4)
                    print("Student deleted successfully!")
                    break
while True:
        print("=" * 38 + " Student Management System " + "=" * 38)
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")
