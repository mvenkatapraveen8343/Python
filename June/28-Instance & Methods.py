class bankaccount:

    bank = "SBI"

    #Instance Attributes

    def __init__(self, account_no, name, balance):

        self.acc_no = account_no
        self.name = name
        self.balance = balance

    #Instance Methods

    def check_balance(self):
        return self.balance

    #Class Methods

    @classmethod

    def changebank(cls):

        cls.bank = "ICICI"
        print("Bank Change Done")

    #Static Methods

    @staticmethod

    def greet():
        print("Thank you for Choosing our Bank.")

account1 = bankaccount("38583658431", "Mahamkli Venkata Praveen", 12000000)
print(account1.bank)
account1.changebank()

account2 = bankaccount("38583658432", "Mahamkli Venkata Ramana", 12000000)
print(account2.bank)
account2.greet()
