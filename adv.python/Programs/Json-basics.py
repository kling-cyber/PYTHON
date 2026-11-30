#JSON - JavaScript Object Notation
#It is in document format
#It is used in Api Calling 
#It is in Raw-Data format
import json
students = {
    "id": 101,
    "Name": "Kavish",
    "Age": 20,
    "Salary": 120000,
    "Department": "CSE"
}
with open('students.json',"w") as file:
    json.dump(students,file,indent=4)
    print("Data has been written to the file successfully.")