from student_service import find_student

#Search by name
result = find_student(name = "Rahul Sharma")
print("Name Searh:", result)

#Search by roll number
result = find_student(roll_no= "101")
print("Roll Number Search:", result)

#Search for a missing student
result = find_student(name= "Unknown Student")
print("Missing Student:", result)

