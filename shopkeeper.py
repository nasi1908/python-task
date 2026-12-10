#Weekly Shopkeeper: Profit or Loss and Percentage
total_cost=0
total_selling=0
for i in range(1,8):
    cp=int(input(f"Enter the cost price of day{i}:"))
    total_cost=total_cost+cp
    sp=int(input(f"Enter the selling price of day{i}:"))
    total_selling=total_selling+sp
print("Total cost price of the whole week=",total_cost)
print("Total selling price of the whole week=",total_selling)

if(total_selling>total_cost):
    profit=total_selling-total_cost
    print("Profit amount is:",profit)
    profit_per=(profit/total_cost)*100
    print("Profit percentage is",profit_per)
elif(total_selling<total_cost):
    loss=total_cost-total_selling
    print("Loss amount is;",loss)
    loss_per=(loss/total_cost)*100
    print("Loss percentage is",loss_per)
else:
    print("No Profit No Loss")
