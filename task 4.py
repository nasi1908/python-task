#Task 1: Unique Number Analyzer (Set)
numbers=set()
print("Enter 10 numbers:")
for i in range(10):
    set2=int(input())
    numbers.add(set2)
#display unique numbers
print(numbers)
#add new number using add
numbers.add(76)
print(numbers)
#remove a particular number
numbers.discard(3)
print(numbers)
#check whether a given number exists in the set using the in operator.
print(4 in numbers)
#Create another set containing 5 numbers.
numbers2={6,7,8,9,4}
print("set2=",numbers2)
#Find the union of both sets.
result=numbers.union(numbers2)
print("union=",result)
#Find the intersection of both sets.
result2=numbers.intersection(numbers2)
print("intersection=",result2)
#Find the difference between the two sets.
result3=numbers.symmetric_difference(numbers2)
print("difference between 2 sets=",result3)
#total number of unique elements using len()
print(len(numbers))


#Task 2: Employee Details Management (Dictionary)
employee = {
    "employee_id": 101,
    "name": "Nasika",
    "age": 22,
    "department": "IT",
    "salary": 25000
}
# Display all employee details
print("Employee Details:")
print(employee)
# Access employee name and salary
print("Employee Name:", employee["name"])
print("Employee Salary:", employee["salary"])
# Add a new key
employee["experience"] = "2 years"
print("After adding experience:")
print(employee)
# Update salary
employee["salary"] = 30000
print("After updating salary:")
print(employee)
# Remove age using pop()
employee.pop("age")
print("After removing age:")
print(employee)
# Display all keys
print("Keys:", employee.keys())
# Display all values
print("Values:", employee.values())
# Display keys and values using items() and loop
print("Employee Details:")
for key, value in employee.items():
    print(key, ":", value)
# Check whether department exists
if "department" in employee:
    print("Department key exists")
else:
    print("Department key does not exist")

