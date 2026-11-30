import os
#create folder and move file
import os 
os.mkdir('new_folder') 
print("folder created")
 #list all files in folder 
files=os.listdir('.') 
for file in files: 
   print(file) 
#eg of list all files in folder
files = os.listdir("C:\\Users\\KAVISH\\Desktop\\Study\\TOPS\\PYTHON\\Adv.python\\programs")
#or
files = os.listdir(r"C:\Users\KAVISH\Desktop\Study\TOPS\PYTHON\Adv.python\programs")
for file in files:
    print(file)
#move files in folder