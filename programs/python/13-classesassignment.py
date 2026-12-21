# Class Name: Student
# Attributes (inside constructor __init__):

# name → student’s name 

# roll_number → student’s roll number 

# math → marks in Math 

# english → marks in English 

# science → marks in Science 

# Methods:

# describe() → print the student’s name, roll number, and marks for all subjects.

# get_average() → calculate and return the average of the three subjects.

# get_grade() → assign a grade based on the average:

# = 90 → "A"

# 75–89 → "B"

# 50–74 → "C"

# < 50 → "Fail"

# Tasks for students:

# Create at least two students with different marks.

# Call describe(), get_average(), and get_grade() for each student.

# Update one subject’s marks directly for a student and print the updated details.

# class Student:
#     def __init__(self, name, roll_number, math, english, science):
#         self.name = name
#         self.roll_number = roll_number
#         self.math = math
#         self.english = english
#         self.science = science

#     def describe(self):
#         print(f"Student: {self.name} (Roll No: {self.roll_number})")
#         print(f"Marks - Math: {self.math}, English: {self.english}, Science: {self.science}")

#     def get_average(self):
#         return (self.math + self.english + self.science) / 3

#     def get_grade(self):
#         avg = self.get_average()
#         if avg >= 90:
#             return "A"
#         elif avg >= 75:
#             return "B"
#         elif avg >= 50:
#             return "C"
#         else:
#             return "Fail"

# student1 = Student("Alice", 101, 85, 78, 92)
# student2 = Student("Bob", 102, 45, 55, 40)

# student1.describe()
# print("Average:", student1.get_average())
# print("Grade:", student1.get_grade())
# print()

# student2.describe()
# print("Average:", student2.get_average())
# print("Grade:", student2.get_grade())

# student2.math = 75
# print("After updating Math marks:")
# student2.describe()
# print("Average:", student2.get_average())
# print("Grade:", student2.get_grade())
