first_name = input("Enter first name: ")
last_name = input("Enter last name: ")
full_name = first_name + " " + last_name
# Display full name
print("Full Name: {}".format(full_name))
# uppercase and lowercase
print("Uppercase:", full_name.upper())
print("Lowercase:", full_name.lower())
# Count total characters
print("Total Characters:", len(full_name))
# Print each character separately, skipping spaces
print("Each character:")
for i in full_name:
    if i == " ":
        continue
    print(i)
# Check whether the name starts with a particular letter
if full_name.startswith("A"):
    print("Name starts with A")
else:
    print("Name does not start with A")
# Display first 3 and last 3 characters
print("First 3 characters:", full_name[:3])
print("Last 3 characters:", full_name[-3:])
