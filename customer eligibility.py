#Write a Python program to check whether a customer is eligible for a discount.
total=int(input("Enter the total amount of shopping:"))
status=input("Enter member or not:")
if(total>=2000)and (status.lower()=="member"):
    print("Eligible for 20% discount")
else:
    print("Not eligible for discount")


#Write a Python program to check whether a student is eligible to attend the final examination.
attendance=int(input("Enter your attendance percentage:"))
marks=int(input("Enter your internal marks:"))
if(attendance>=75 and marks>=40):
    print("Eligible for examination")
else:
    print("Not eligible for examination")

