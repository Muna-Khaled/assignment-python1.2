class user:
    def __init__(self,name , email):
        self.name = name
        self.email = email

    def display_info(self):
        print("the name is :", self.name)
        print("the email is :", self.email)

class bankAccount:
    def __init__(self , owner ,balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self , amount):
        self.balance += amount

    def withdraw(self ,amount):
        if self.balance >= amount:
            self.balance -= amount
    
    def display(self):
        self.owner.display_info()
        print("the balance is : ", self.balance)

Alice= user("Alice","alice@example.com")
Alice_account= bankAccount(Alice,500)
Alice_account.deposit(200)
Alice_account.withdraw(150)
Alice_account.display()

print("------------------------------------------")

bob= user("bob","bob@example.com")
bob_account= bankAccount(bob,1000)
bob_account.withdraw(300)
bob_account.deposit(50)
bob_account.withdraw(900)
bob_account.display()


print("------------------------------------------")

charlie= user("charlie","charlie@example.com")
charlie_account= bankAccount(charlie,0)
charlie_account.withdraw(100)
charlie_account.deposit(500)
charlie_account.deposit(250)
charlie_account.withdraw(100)
charlie_account.display()

        