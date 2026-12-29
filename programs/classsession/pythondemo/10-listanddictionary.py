print("shopping list")
cart=[]
cart.append("milk")
cart.append("bread")
cart.append("eggs")
print(cart)
print(" no of items in cart",len(cart))
cart.sort()
print("after sorting:",cart)
searchitem=input("Enter item to search: ")
if searchitem in cart:
    print(searchitem," is available in cart")
else:
    print(searchitem," is not available in cart")

print("dictionary example")
student={"name":"Alice","age":20,"grade":"A"}
print(student)
print("Student name:",student["name"])
print("Student age:",student["age"])
print("Student grade:",student["grade"])