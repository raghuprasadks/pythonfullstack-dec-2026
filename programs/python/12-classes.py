#  In Python, a class is like a blueprint for creating your own custom data types, called objects.
#  Just like a blueprint helps you build a house, 
#  a class helps you build multiple objects with similar characteristics and behaviors.
#  We use classes when we want to group related data (like floor, color, purpose of a buidling) 
#  and functionality (like describing the building or isluxury).
#  This makes our code more organized, reusable, and easier to manage — especially in big projects.

# Normal data types like lists and dictionaries are mostly for storing data (attributes/properties).

# Classes let you combine data (attributes) and behavior (methods) in one place, so your objects can do things, not just hold info.

# __init__() is a special method called a constructor, which runs automatically when you create an object.
# It is used to initialize the object’s properties (attributes).
# The first parameter of __init__ (and other methods) is always 'self',
# which represents the specific object being created or used.
# # Using 'self', we can assign or access attributes that belong to that object.
# __init__() ensures each object knows what data it should hold and what the initial values of that data are.


# Purpose of __init__()

# Uniformity of attributes across objects

# Every object created from the class will have the same set of attributes, ensuring a consistent structure.

# Example: All Building objects will have floors, color, purpose, and price.

# Initialization of data

# __init__() allows you to assign initial values to each object’s attributes automatically.

# This prevents uninitialized or missing data and avoids repetitive manual assignment.

# 1)  Example of a class in Python using buidling class

# Class as a blueprint for buildings

# class Building: This is the blueprint — it defines what a building should have (floors, color, purpose,price)
#  and what it can do (describe ,check if a property is luxury).

# building1, building2: These are objects or real buildings made using the blueprint.

# Just like how you can build many buildings from one architectural design,
#  you can create many objects from one class.

# class Building:
#     def __init__(self, floors, color, purpose, price):
#         self.floors = floors
#         self.color = color
#         self.purpose = purpose
#         self.price = price

#     def describe(self):
#         print(f"This is a {self.color} {self.purpose} building with {self.floors} floors, priced at ₹{self.price}.")

#     def is_luxury(self):
#         if self.price >= 1_00_00_000:  # ₹1 crore or more
#             print("This is a luxury property.")
#         else:
#             print("This is not a luxury property.")

# # # # # # Creating buildings

# building1 = Building(5, "blue", "residential",750000)
# building2 = Building(10, "grey", "commercial", 25000000)

# # # Use case

# building1.describe()
# building1.is_luxury()

# building2.describe()
# building2.is_luxury()

# # Update color after renovation
# print(building1.color)
# building1.color = "green"
# building1.describe()

# Note:
# In Python, everything is an object — even normal data types like:
# int, float, string, list, tuple, dictionary, etc.
# They all have properties (attributes) and behaviors (methods).
# For example:
# "hello".upper()  # Here, string is an object calling its method 'upper'
# [1, 2, 3].append(4)  # List object calling 'append' method

# But with classes, we create our own custom data types (objects),
# defining the properties and behaviors specific to what we want,
# instead of using the built-in ones.
# This lets us model real-world things or concepts in code more precisely.

# A class is a blueprint that defines a custom datatype, 
# and objects are the real-world values created from it
