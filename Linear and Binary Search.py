
def menu(): 
  print("Menu:")  
  print("1.Accept Id")
  print("2.Linear Search")
  print("3.Binary Search")
  print("4.Exit")

def input_elements():
    n = int(input("Enter the number of elements: "))
    elements = []
    for i in range(n):
        ele = int(input("Enter element:"))
        elements.append(ele)
    return elements

def linear_search(arr, item):
    for i in range(len(arr)):
        if arr[i] == item:
            print(item,"is found at index",i)
            return True
    print(item,"is not found")
    return False

def binary_search(arr, target):
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            print(target,"is found at",mid)
            return True
        elif arr[mid] > target:
            right = mid - 1
        else:
            left = mid + 1
    print(target,"is not found")

flag = True    
while True:
 menu()
 choice = int(input("Enter the Choice(1-4)"))
 if (choice==1):
  elements = input_elements()
  print("Original List:", elements)

 elif (choice==2):
  item_to_search = int(input("Enter the number to be searched using Linear Search: "))
  linear_search(elements, item_to_search)

 elif (choice==3):
  sorted_list = sorted(elements)
  print("Sorted List:", sorted_list)
  binary_item = int(input("Enter the number to be searched using Binary Search: "))
  binary_search(sorted_list, binary_item)

 elif (choice==4):
   flag = False     
   print("Exiting the Program, Thank You!!")
 
 else:
    print("Invalid Choice, Please Try Again!!")
 if flag == False:
   exit()


    