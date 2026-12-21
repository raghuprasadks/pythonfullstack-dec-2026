# """
# Operators
# """
# print("operators - Arithmetic,Relational,Logical")
# print("Arithmetic : +,-,*,/,//")
# #single line comment
# num1=9
# num2=4

# print(num1+num2)
# print(num1-num2)
# print(num1*num2)
# print(num1/num2)
# print(num1//num2)

# print("/ ",num1/num2)
# print("// ",num1//num2)

# print("relational operators >,<,>=,<=,==,!=")
# result = num1>num2

# print("num1 > num2 is ",result)

# print("local - and , or , not")
# num3=10
# result = num1>num2 and num3>num2
# result1  = num1>num2 or num3<num2
# print("num1>num2 and num3>num2 ",result)
# print("num1>num2 or num3<num2 ",result1)


# =>conditionals

# Conditionals are used to make decisions in a Python program based on certain conditions.

# - Two possibilities: Use if-else.
# - More than two possibilities: Use if-elif-else.

# 1. If-Else — Voting Eligibility

# print("Check Voting Eligibility")

# age = int(input("Enter your age: "))

# if age >= 18:
#     print("You are eligible to vote")
# else:
#     print("You are not eligible to vote")

# If-Elif-Else — Student Grade Calculation

# Write a Python program to display a student's grade based on their marks.
# - Marks 90 and above: Grade A
# - Marks 75 to 89: Grade B
# - Marks 60 to 74: Grade C
# - Marks 40 to 59: Grade D
# - Marks below 40: Fail


# print("Student Grade Calculation")

# marks = int(input("Enter your marks: "))

# if marks >= 90:
#     print("Grade A")
# elif marks >= 75:
#     print("Grade B")
# elif marks >= 60:
#     print("Grade C")
# elif marks >= 40:
#     print("Grade D")
# else:
#     print("Fail")