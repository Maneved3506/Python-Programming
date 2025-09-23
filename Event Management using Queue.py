def menu():
print("Menu :")
print("1.Add Event")
print("2.Process Event")
print("3.Display Pending Events")
print("4.Cancel Event")
print("5.Exit")
def add_event(Data):
Event_Queue.append(Data)
print(*Event_Queue)
return Event_Queue
def process_event():
if Event_Queue:
X = Event_Queue.pop(0)
print(f"The Event {X} has been Processed")
print("Remaining Queue is :", *Event_Queue)
else:
print("No Event to Process")
def display_event():
if Event_Queue:
for event in Event_Queue:
print(*event)
else:
print("No Pending Events to be Displayed")
def cancel_event(event_name):
if event_name in Event_Queue:
Event_Queue.remove(event_name)
print(*Event_Queue)
else:
print("No Elements to Cancel")
Event_Queue = []
flag = True
while True:
menu()
choice = int(input("Enter the Number Between (1-5)"))
if (choice == 1):
Data=input("Enter the Event")
add_event(Data)
elif (choice == 2):
process_event()
elif (choice == 3):
display_event()
elif (choice == 4):
event_name = input("Enter the Event to Cancel")
cancel_event(event_name)
elif (choice == 5):
flag = False
print("Exiting the Program, Thank You!!")
else:
print("Invalid Choice, Please Try Again!!")
if flag == False:
exit()
