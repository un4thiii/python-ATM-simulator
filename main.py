#THIS IS THE LOGIN PHASE OF THE BANK
correctPin=1234
maxAttempts=0
userInput=0

while userInput!=correctPin and maxAttempts<3:
    userInput=int(input("Please enter a PIN :"))

    if userInput!=correctPin:
        print("Incorrect Pin")
        maxAttempts=maxAttempts +1

    else:
        print("Access granted")

if maxAttempts == 3 and userInput != correctPin:
    print("Account locked")


##now we create the bank's menu
if userInput == correctPin:
    print("Welcome to Unathi's Bank!")
    balance=5000.00
    choice=0
   
    while choice!=4:
     print("1.Check Balance")
     print("2.Deposit Money")
     print("3.Withdraw Money")
     print("4.Exit")

     choice=int(input("Please select an option :"))

     if choice==1:
        print(f"Your current balance is :{balance}  ")        

     elif choice==2:
        deposit=float(input("Enter Deposit amount :"))
        if deposit>0:
           balance=deposit+balance
           print(f"Your updated balance is:{balance}")
        else:
           print("ERROR!,Invalid Amount ")
           
           


     elif choice==3 :
        withdrawal=float(input("Enter the withdrawal amount:"))
        if withdrawal<=0:
           print("Invalid withdrawal amount")

        elif withdrawal>balance:
           print("Invalid Amount!")

        else:
           balance=balance-withdrawal
           print(f"Your remaining balance is : {balance}")

        

           
     elif choice==4:
        print("Thank you for banking with us")
     else:
        print("ERROR!,Please enter a valid selection.")


 


   
    


    