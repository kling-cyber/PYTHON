file=open("employee_data.xlsx","w")
if file.mode=='w':
    file.write("Employee ID, Name, Department, Salary\n")
    file.write("1, John Doe, Sales, 50000\n")
    file.write("2, Jane Smith, Marketing, 60000\n")
    file.write("3, Emily Johnson, IT, 70000\n")
file.close()