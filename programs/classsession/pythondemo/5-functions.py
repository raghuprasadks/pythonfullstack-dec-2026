"""
C program function
void main(){
printf("Welcome to the C program");
}
int main(){
printf("Welcome to the C program");
return 0;
}
"""
#function without parameter and without return type
def greet():
    print("Welcome to the python program")
greet()
greet()
#function with parameter and without return type
def add(num1,num2):
    result = num1+num2
    print(result)
add(10,20)
#function with parameter and with return type
def multiply(num1,num2):
    result = num1*num2
    return result
res=multiply(10,20)
print("result of multiplication:", res)
"""
1. write a function to calculate simple interest
2. write a function to calculate area of circle
"""