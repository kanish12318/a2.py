def add(x,y):
    return x+y
def substract(x,y):
    return x-y
def multiply(x,y):
    return x*y
def divide(x,y):
    return x/y
print("1. addition")
print("2. substract")
print("3. multiply")
print("4. diviide")
choice=input("enter your choice :")
num1= int(input("enter your first number:"))
num2= int(input("enter your second number:"))
if choice=="1":
    print("result:", add(num1,num2))
elif choice=="2":
     print("result:", substract(num1,num2))
elif choice=="3":
    print("result:", multiply(num1,num2))
elif choice=="4":
    print("result:", divide(num1,num2))
else:
    print("invalid choice")
