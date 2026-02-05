#Console Based ATM

#Uses Dictionary Account Number : [Name, Balance, PIN]

users = {
         "38583658431" : ["M.Venkata Praveen", 5000, 1234],
         "38583658432" : ["B.Raju", 10000, 3456],
         "38583658433" : ["K.Jagadeesh", 2000, 1101],
         "38583658434" : ["T.Rajesh", 1500, 9987],
         "38583658435" : ["G.Kiran", 1000, 5678],
         "38583658436" : ["N.Lokesh", 15000, 7676],
         "38583658437" : ["D.Ajay", 8000, 2468]
         }

print("*******Welcome to ATM*******")
print()

account_no = input("Please Enter Your Account Number : ")
transactions = []

if account_no in users:
    max_attempts = 3
    attempt = 1
    active_session = True
    while attempt <= max_attempts:
        user_pin = int(input("Please Enter Your PIN : "))

        if user_pin == users [account_no][-1]:
            print("Pin Matches Proceed.")
            
            break

        else:
            remaining_attempts = max_attempts - attempt
            if remaining_attempts == 0:
                print("You Have Reached Maximum Number of Attempts. Please Visit After 24 Hours.")
                active_session = False
                break

            print(f"You entered incorrect PIN.Remaining Attempts : {remaining_attempts}.")

            attempt += 1
            
    while True and active_session :
        print("=================================================")
        print("Choose the option.Please enter the option number.")
        print("=================================================")
        print("1.Deposit")
        print("2.WithDrawl")
        print("3.Balance Enquiry")
        print("4.Mini Statement")
        print("5.PIN Change")
        print("6.Exit")

        choice = int(input("Please enter the option number : "))

        if choice == 1:
            print("You have Chosen to Deposit")
            amount = int(input("Enter the Amount you want to Deposit : "))
            if amount > 0:
                users[account_no][1] += amount
                transactions.append(f"{amount} is deposited.")
                print("======================================")
                print(f"Rs.{amount} Amount Deposited Successfully.")
                print("======================================")
            else:
                print("Invalid Amount.")

        elif choice == 2:
            print("You have chosen Withdrawl.")
            amount = int(input("Please enter the amount : "))
            if amount > users[account_no][1]:
                print("=====================")
                print("Insufficient Balance.")
                print("=====================")
            else:
                users[account_no][1] -= amount
                transactions.append(f"{amount} is withdrawn.")
                print("=================================")
                print(f"Please Collect the Cash : Rs.{amount}")
                print("=================================")
 
        elif choice == 3:
            print("You have chosen for Balance Enquiry.")
            print("=================================")
            print(f"Your current balance is : Rs.{users[account_no][1]}")
            print("=================================")

        elif choice == 4:
            if len(transactions) <= 5:
                for i in transactions[::-1]:
                    print("==================")
                    print(i)
                    print("==================")

            if len(transactions) > 5:
                n = len(transactions)
                for i in transactions[n-5::-1]:
                    print("==================")
                    print(i)
                    print("==================")

        elif choice == 5:
            user_pin = int(input("Please enter the PIN : "))
            if user_pin == users[account_no][-1]:
                print("Proceed with PIN Change")
                new_pin = int(input("Please enter the New PIN : "))
                confirm_pin = int(input("Please Confirm New PIN : "))
                if new_pin == confirm_pin:
                    users[account_no][-1] = new_pin
                    print("=========================")
                    print("PIN changed successfully.")
                    print("=========================")
                else:
                    print("========================")
                    print("PIN Confirmation Failed.")
                    print("========================")

            else:
                print("===============================")
                print("Incorrect PIN.Please Try Again.")
                print("===============================")
            

        elif choice == 6:
            print("=======================")
            print("Thank You. Visit Again.")
            print("=======================")
            break


else:
    print("==================================")
    print("Account Does Not Exist. Thank You.")
    print("==================================")
