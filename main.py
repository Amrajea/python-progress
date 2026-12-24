import json
print("### To Do List ")
print("This app will help you listing your work on the day. ###")
def addToDo():
   the_task = input("Enter your task: ")
   return the_task
tasks = [addToDo()]
with open("lists.txt", "w") as file:
   json.dump(tasks, file)
with open("lists.txt", "r") as file:
   load_list = json.load(file)
print(load_list)


# Note : it overwrite itself and i have used for research Google AI / Hexagon for it  
