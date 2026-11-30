#use of readline function 
#read single line from a file
file=open("list.txt","r")
if file.mode=='r':
    print(file.readline())
else:
    print("File not found")
file.close()
#read multiple lines from a file
file=open("list.txt","r")
if file.mode=='r':
    print(file.readlines())
    file.close()
else:
    print("File not found")
    file.close()