"""#Task 1: Student Marks Management (List)
marks = []
for i in range(5):
    mark = int(input("Enter student mark: "))
    marks.append(mark)
print("Student Marks:", marks)
#Add a new mark using append()
marks.append(85)
print("After append:", marks)
#Insert a mark at the second position
marks.insert(1, 90)
print("After insert:", marks)
#Remove a particular mark
marks.remove(90)
print("After remove:", marks)
#highest and lowest marks
print("Highest Mark:", max(marks))
print("Lowest Mark:", min(marks))
#total and average
total = sum(marks)
average = total / len(marks)
print("Total Marks:", total)
print("Average Marks:", average)
#ascending order
marks.sort()
print("Ascending Order:", marks)
#students who scored above 75
count = 0
for mark in marks:
    if mark > 75:
        count = count + 1
print("Students scored above 75:", count)
#marks greater than or equal to 50
print("Marks greater than or equal to 50:")
for mark in marks:
    if mark >= 50:
        print(mark)"""




#Task 2: Shopping Cart Management (Tuple)
products = ("Apple", "Milk", "Bread", "Rice", "Apple")
print("Shopping Cart:", products)
#first and last products
print("First Product:", products[0])
print("Last Product:", products[-1])
#first 3 products using slicing
print("First 3 Products:", products[:3])
# Check whether a product is available
if "Milk" in products:
    print("Milk is available")
else:
    print("Milk is not available")
#Count how many times a product appears
print("Apple Count:", products.count("Apple"))
#position of a product
print("Position of Bread:", products.index("Bread"))
# Concatenate another tuple
new_products = ("Juice", "Eggs")
products = products + new_products
print("After Adding Products:", products)
# Repeat the tuple twice
print("Repeated Tuple:", products * 2)
# Display each product separately using a loop
print("Each Product:")
for product in products:
    print(product)

