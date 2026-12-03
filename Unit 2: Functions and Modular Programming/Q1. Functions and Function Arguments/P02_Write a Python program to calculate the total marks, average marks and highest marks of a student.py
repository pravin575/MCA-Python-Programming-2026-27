# Write a Python program to calculate the total marks, average marks and highest marks of a student.
# •	Accept student name and subject details.
# •	Use *args to accept marks of multiple subjects.
# •	Use **kwargs to accept additional student information such as roll number and class.
# •	Return total, average and highest marks from a function.
# •	Display the student result using formatted output.


# Taking input first
name = input("Enter student name: ")
roll_no = int(input("Enter roll number: "))

n = int(input("Enter number of subjects: "))

marks = []

for i in range(n):
    mark = int(input("Enter marks: "))
    marks.append(mark)


# Defining function after input
def student_result(name, *marks, **info):

    total = sum(marks)
    average = total / len(marks)
    highest = max(marks)

    return total, average, highest


# Calling function
total, average, highest = student_result(
    name, *marks, roll_no=roll_no
)


# Display result
print("Student Name:", name)
print("Roll Number:", roll_no)
print("Total:", total)
print("Average:", average)
print("Highest:", highest)




# Enter student name: Pravin
# Enter roll number: 21
# Enter number of subjects: 4
# Enter marks: 80
# Enter marks: 90
# Enter marks: 85
# Enter marks: 95

# Student Name: Pravin
# Roll Number: 21
# Total: 350
# Average: 87.5
# Highest: 95
