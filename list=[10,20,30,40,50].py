# Create a list with at least five elements and Print the list.
list=[10,20,30,40,50]
print("MY List", list)

# Take user input and add this element to the end of the list.
user_input=input("Enter a element for list : ")
list.append(user_input)
print("Updtaed list after element added",list)

# Remove a user entered element from the list.
minus_element=input("Enter an elment to remove from the list")
list.remove(user_input)
print("after removing element added in list",list)

# Access and print an element at a user specified index.
index = int(input("Ente an index to access element :"))
if 0<=index <len(list):
    print("Elemnet at index{index}:",list[index])
else:
    print("Invalid index!")

# Create a tuple with at least three elements.
tuple=(100,200,300)
print("\n Tuple:", tuple)  

# Try to modify an element in the tuple to show that they are immutable.
try:
  tuple[0] = 500  # This will raise an error
except TypeError as e:
    print("Error when trying to modify tuple:", e)

# Access and print an element from the tuple.
print("Element at index 1 in tuple:", tuple[1])