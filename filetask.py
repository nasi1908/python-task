#Student Details
name=input("Enter your name:")
age=input("Enter your age:")
course=input("Enter your course:")
file=open("student.txt","w")
file.write("Student Name:"+name+"\n")
file.write("Student Age:"+age+"\n")
file.write("Student course:"+course)
file=open("Student.txt","r")
result=file.read()
print("students Details:")
print(result)


# Multiple Lines
file=open("notes.txt","w")
file.write("this is sentence one \n")
file.write("this is sentence two \n")
file.write("this is sentence three \n")
file.write("this is sentence four \n")
file.write("this is sentence five \n")
file=open("notes.txt","r")
result=file.readlines()
print(result)
print("count of the sentences =",len(result))

