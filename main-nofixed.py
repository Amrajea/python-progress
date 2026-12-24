print("### Calculator ###")
print("Just + and * and - ")
num1 = float(input("Enter The First number: "))
op = float(input("enter the operation */-/+ : "))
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


# Note : I forgot to remove the  ""  on the If's, it will not complete running for sure but i loved to just put what did i fixed (:
