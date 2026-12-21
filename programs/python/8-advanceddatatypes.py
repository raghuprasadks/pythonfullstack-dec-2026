# =>list

# List items are ordered, changeable, and allow duplicate values.

# print("Create a dynamic list of your friends")

# friends=[]
# friends.append("Ramesh")
# friends.append("Ramya")
# friends.append("Abdul")
# print(friends)
# print("length of list ",len(friends))
# friends.append(4)
# print(friends)

# print("create a dynamics list of your favourite food")

# foodlist=[]
# totalnum=int(input("Enter the number of food which you like "))
# for num in range(totalnum):
#     food = input("Enter the food which you like")
#     foodlist.append(food)
# print("my favourite food ",foodlist)

# A tuple is a collection which is ordered, unchangeable, and allows duplicate values.

# print("Create a tuple of your friends")

# friends = ("Ramesh", "Ramya", "Abdul")
# print(friends)
# print("Length of tuple ", len(friends))

# print("Access a friend")
# print(friends[0])

# print("Create a tuple of your favourite food")

# totalnum = int(input("Enter the number of food which you like "))

# foodlist = []

# for num in range(totalnum):
#     food = input("Enter the food which you like ")
#     foodlist.append(food)

# foodtuple = tuple(foodlist)

# print("My favourite food ", foodtuple)

# =>set

# # A set is a collection which is unordered, changeable, and does not allow duplicate values.

# print("Create a set of your friends")

# friends = set()
# friends.add("Ramesh")
# friends.add("Ramya")
# friends.add("Abdul")

# print(friends)
# print("Length of set ", len(friends))

# # Adding a duplicate value
# friends.add("Ramesh")
# print(friends)

# =>dictionary

# A dictionary is a collection which is ordered*, changeable and do not allow duplicates keys 
# but allow duplicate values.

# print("dynamic dictionary of aadhars number of your family members")

# total=int(input("Enter total number of people in your family"))

# aadhardict={}
# for num  in range(total):
#     name=input("Enter name")
#     aadhar = input("Enter aadhar number")
#     aadhardict[name] = aadhar

# print("details of my family aadhar numbers",aadhardict)

# looping over a ditionary

# car = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }

# =>default loops over keys

# for x in car:
#   print(x)

# =>loops over values

# for x in car.values():
#   print(x)

# =>loop over items

# for x, y in car.items():
#   print(x, y)
               


