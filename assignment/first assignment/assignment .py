print("Welcome to DPLMS student registration System")
courses=["AI/ML",'Javascript','Flutter','MERN Stack']
for course in courses:
    print(course)
    

student_name=input("enter the student name ")
email=input("enter the email ")
age=int(input("enter the age of student  "))
course=input("enter the course name ")
if course in courses:
    print("registration successfull.") 
    student={
    "name":student_name, 
    "email":email,
    "age":age, 
    "course":course
    }
else:
    print("Course Not Available")
   
print(f"Student detail:\n {student}")

