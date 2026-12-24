import json

print ("Welcome to the To-Do-List app !")
print ("Let's make your first task !")
def addList():
   the_task = input("Enter your task: ")
   return the_task
   

tasks = [addList()]
with open("list.txt", "w") as file:
   json.dump(tasks, file)
   print("Task was saved on : list.txt")

with open("list.txt", "r") as file:
  list_load = json.load(file)

print (list_load)


# This one also overwrite itself but i built it from scratch with the knowledge that i got with W3School and the code before
