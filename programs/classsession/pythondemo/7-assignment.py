name=input("Enter your name: ")
print("Your name is  ",name)
def evenorodd(num):
    if num%2==0:
        print(num, "is an Even number")
    else:
        print(num, "is an Odd number")
#evenorodd(10)
#evenorodd(15)
#type casting
num=int(input("Enter a number to check even or odd: "))
evenorodd(num)
