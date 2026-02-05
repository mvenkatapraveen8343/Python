#Create a class Vehicle with attributes like brand and a method start_engine().
#Inherit two classes Car and Bike from Vehicle.
'''
class Vehicle:

    def __init__(self, brand):

        self.brand = brand

    def start_engine(self):

        print(self.brand,"Engine Started.")

class Car(Vehicle):

    def open_sunroof(self):
        print(self.brand,"Sunroof is Now Opened.")

class Bike(Vehicle):

    def pop_wheelie(self):
        print(self.brand,"is on Pop Wheelie")

my_car = Car("Range Rover")
my_bike = Bike("Hero Honda")

my_car.start_engine()
my_car.open_sunroof()

my_bike.start_engine()
my_bike.pop_wheelie()
'''
#Design a base class BankAccount with attributes like account_number and balance,
#and methods deposit() and display_balance().

class BankAccount:

    def __init__(self, account_no, balance):

        self.acc_no = account_no
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount:.2f} successfully Deposited")
        else:
            print("Invalid Amount")

    def display_balance(self):

        print(f"{self.acc_no}: Balance is {self.balance:.2f}")

class SavingsAccount(BankAccount):

    def calculate_interest(self, rate):
        interest = self.balance * rate /100
        print(f"Interest for {self.acc_no} with {rate:.2f}% : ₹{interest:.2f}")

class CurrentAccount(BankAccount):

    def overdraft_limit(self, limit):
        print(f"Your Account {self.acc_no} has an overdraft limit of ₹{limit:.2f}")

account_no = int(input("Enter Account Number : "))
balance = float(input("Enter Account Balance : "))


savings = SavingsAccount(account_no, balance)
savings_amount = float(input("Enter the Savings Amount to Deposit :  "))
savings.deposit(savings_amount)
savings.display_balance()
rate = float(input("Enter the Rate : "))
savings.calculate_interest(rate)
savings.display_balance()


current = CurrentAccount(account_no, balance)
current_amount = float(input("Enter the Current Amount to Deposit :  "))
current.deposit(current_amount)
current.display_balance()
limit = float(input("Limit of Current Account : "))
current.overdraft_limit(limit)
current.display_balance()

