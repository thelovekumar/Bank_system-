balance=0

def check_balance():
    print("Total balance in your acc is:",balance)

def deposit_cash(amt):
    global balance
    balance  = balance+amt
    print(amt,"Rs.deposited!s")

def withdraw_cash(amt):
    global balance
    balance = balance-amt
    print(amt,"Rs.withdrawn!")

while True:
    ch = int(input("\n\nEnter choice:\n1.check Balance \n2.sDeposit cash \n3.withdraw cash \n4.Exit:"))    
    if ch==1:
        check_balance()

    elif ch==2:
        d_amt=int(input("Enter Amount To deposit:"))
        deposit_cash(d_amt)

    elif ch==3:
        w_amt = int(input("Enter Amount To withdraw:"))
        withdraw_cash(w_amt)

    elif ch==4:
        print("Exiting....")
        break
    else:
        print("Invalid choice....")