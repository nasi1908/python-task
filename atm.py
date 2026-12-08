#Simple ATM Security Check
#Name your function check_pin
def check_pin(entered_pin):
    if(entered_pin=="1234"):
        return True
    else:
        return False
def bank_action(action_type,entered_pin):
    result = check_pin(entered_pin)
    if(result==True):
        if(action_type=="balance"):
            print("Your balance is...")
        elif(action_type=="withdraw"):
            print("withdrawal successfully completed")
        else:
            print("invalid action")
    else:
        print("Incorrect PIN, access denied")
        
a=input("enter your pin:")
b=input("balance/withdraw:")

bank_action(b,a)
        
    
