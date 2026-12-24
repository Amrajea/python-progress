print("### Calculator ###")
print("Just + and * and - ")
num1 = float(input("Enter The First number: "))
op = input("enter the operation */-/+ : ")
num2 = float(input("Enter The Second number: "))
if  op == "+":
   print(num1 + num2)
elif op == "-":
   print(num1 - num2)
elif op == "*":
   print(num1 * num2)
else:
   print("This value was not found")
while num1 == "":
   float(input("Enter The First number: "))
while num2 == "":
   float(input("Enter The Second number: "))
while op == "":
   float(input("enter the operation */-/+ : "))


# That is the fix of the main-nofixed.py ! hope you love it !
