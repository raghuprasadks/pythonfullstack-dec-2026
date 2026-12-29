class Calculator():
    def addition(self,num1,num2):
        return num1+num2    
    def subtraction(self,num1,num2):
        return num1-num2
    def multiplication(self,num1,num2):
        return num1*num2
    def division(self,num1,num2):
        return num1/num2
mycalc1=Calculator()
print("mycalci1 is the object of Calculator class")
result=mycalc1.addition(10,20)
print("Result of addition:", result)
result=mycalc1.subtraction(10,20)
print("Result of subtraction:", result)
result=mycalc1.multiplication(10,20)
print("Result of multiplication:", result)
mycalc2=Calculator()
print("mycalci2 is the object of Calculator class")
result=mycalc2.addition(200,400)
print("Result of addition:", result)