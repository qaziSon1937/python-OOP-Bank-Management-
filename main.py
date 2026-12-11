import json
import string
import random
from pathlib import Path


class Bank:
    database = Path(__file__).with_name("data.json")
    data = []
    if database.exists() and database.stat().st_size > 0:
        with database.open("r", encoding="utf-8") as file:
            data = json.load(file)

    @classmethod
    def __update(cls):
        with open(cls.database,"w") as fs:
            fs.write(json.dumps(Bank.data))

    @classmethod
    def __generate_account_number(cls):
        alpha=random.choices(string.ascii_uppercase, k=2)
        number=random.choices(string.digits,k=3)
        spchar=random.choices("!@#$%&*^", k=1)
        id=alpha+number+spchar
        random.shuffle(id)
        return "".join(id)        
        
    def deposit(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your pin: ")

        userdata=[i for i in Bank.data if i["account_number"] == account_number and str(i["pin"]) == pin]

        if not userdata:
            print("Account not found")
            return

        amount=int(input("Enter the amount to deposit: "))

        userdata[0]["balance"] +=amount

        Bank.__update()
        print(f"Amount deposited successfully. New balance: {userdata[0]['balance']}")

    def withdraw(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your pin: ")

        userdata=[i for i in Bank.data if i["account_number"] == account_number and str(i["pin"]) == pin]

        if not userdata:
            print("Account not found")
            return

        amount=int(input("Enter the amount to withdraw: "))

        if amount>userdata[0]["balance"]:
            print("Insufficient balance")
        else:
            userdata[0]["balance"] -=amount
            Bank.__update()
            print(f"Amount withdraw successfully. New balance: {userdata[0]['balance']}")

    def showdetails(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your pin: ")

        userdata=[i for i in Bank.data if i["account_number"] == account_number and str(i["pin"]) == pin]

        if not userdata:
            print("Account not found")
            return

        print("your information are: \n \n \n")
        for i in userdata[0]:
            print(f"{i}: {userdata[0][i]}")

    def updateDetails(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your pin: ")

        userdata=[i for i in Bank.data if i["account_number"] == account_number and str(i["pin"]) == pin]

        if not userdata:
            print("Account not found")
            return

        print("What do you want to update?")
        print("1. Name")
        print("2. Email")
        print("3. pin")

        choice=int(input("Enter your choice: "))

        if choice==1:
            new_name=input("Enter your new name: ")
            userdata[0]["name"]=new_name
            Bank.__update()
            print("Name updated successfully")

        elif choice==2:
            new_Email=int(input("Enter your new Email: "))
            userdata[0]["email"]=new_Email
            Bank.__update()
            print("Email updated successfully")

        elif choice==3:
            new_pin=input("Enter your new pin: ")
            userdata[0]["pin"]=new_pin
            Bank.__update()
            print("pin updated successfully")

    def deleteAccount(self):
        account_number=input("Enter your account number: ")
        pin=input("Enter your pin: ")

        userdata=[i for i in Bank.data if i["account_number"] == account_number and str(i["pin"]) == pin]

        if not userdata:
            print("Account not found")
            return

        confirm=input("Are you sure you want to delete your account? (y/n): ")
        if confirm.lower()=="y":
            index= Bank.data.index(userdata[0])
            Bank.data.pop(index)
            Bank.__update()
            print("Account deleted successfully")
            



    def create_account(self):
        data={
           "name":input("Enter your name: "),
            "age":int(input("Enter your age: ")),
            "email":input("Enter your email: "),
            "pin":int(input("Enter your pin: ")),
            "account_number": Bank.__generate_account_number(),
            "balance":0
        }
        if data["age"]<18 or len(str(data["pin"]))!=4:
            print("You are not eligible to create an account")
        else:
            print("Account created successfully")
            for i in data:
                print(f"{i}: {data[i]}")
            print("Please Note down Your account number: ",data["account_number"])

            Bank.data.append(data)
            Bank.__update()


    


user=Bank()




print("print 1 for creating an account")
print("print 2 for depositing an amount in bank account")
print("print 3 for withdrawing money from bank account")
print("print 4 for details of account")
print("print 5 for updating the details of account")
print("print 6 for deleting the account")

check=int(input("Enter your choice: "))

if check==1:
    user.create_account()

if check==2:
    user.deposit()

if check==3:
    user.withdraw()

if check==4:
    user.showdetails()

if check==5:
    user.updateDetails()

if check==6:
    user.deleteAccount()  
