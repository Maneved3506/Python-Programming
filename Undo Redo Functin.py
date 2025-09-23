def menu():
print("Menu :")
print("1.Make Changes")
print("2.Undo Change")
print("3.Redo Change")
print("4.Display Data")
print("5.Exit")
def make_changes():
Data=input("Enter the Data")
Undo_Stack.append(Data)
Redo_Stack.clear()
print(*Undo_Stack)
return Undo_Stack
def undo_change():
if Undo_Stack:
X = Undo_Stack.pop()
Redo_Stack.append(X)
else:
print("No Changes to Undo")
def redo_change():
if Redo_Stack:
Y = Redo_Stack.pop()
Undo_Stack.append(Y)
else:
print("No Changes to Redo")
def display_data():
print(*Undo_Stack)
Undo_Stack = []
Redo_Stack = []
flag = True
while True:
menu()
choice = int(input("Enter the Number Between (1-5)"))
if (choice == 1):
make_changes()
elif (choice == 2):
undo_change()
elif (choice == 3):
redo_change()
elif (choice == 4):
display_data()
elif (choice == 5):
flag = False
print("Exiting the Program, Thank You!!")
else:
print("Invalid Choice, Please Try Again!!")
if flag == False:
exit()
