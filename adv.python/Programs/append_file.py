#use of append in file
file=open("list.txt","a")
file.write("New item\n")
file.close()
#or
with open("list.txt","a+") as file:
    txt="\n i have started my b.tech"
    file.write(txt)
    file.seek(0)
    print(file.read())