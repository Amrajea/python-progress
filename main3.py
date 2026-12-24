import json

print ("Welcome to the To-Do-List app !")
print ("Let's make your first task !")
def addList():
   the_task = input("Enter your task: ")
   return the_task
try:
   with open("list.txt", "r", encoding="utf-8") as file:
    tasks = json.load(file)
except FileNotFoundError:
   tasks = []
tasks.append(addList())
with open("list.txt", "w", encoding="utf-8") as file:
    file.write("\n### Tasks")

with open("list.txt", "w", encoding="utf-8") as file:
   json.dump(tasks, file)
   print("Task was saved on : list.txt")

with open("list.txt", "r") as file:
  list_load = json.load(file)
print (list_load)

# this one is the (Completed) one. You can add a task without overwriting , it dose not crash out if the file dosen't exist, also the try function i don't think so that it is the best way but it is what it is
# also the ### Tasks dose not show up here LOL
