from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["bankdb"]
users = db["accounts"]

def create_account():
    name = input("Enter Name: ")
    balance = float(input("Enter Initial Balance: "))
    users.insert_one({"name": name, "balance": balance})
    print("✅ Account Created Successfully!")

def deposit():
    name = input("Enter Name: ")
    amount = float(input("Deposit Amount: "))
    users.update_one({"name": name}, {"$inc": {"balance": amount}})
    print("✅ Amount Deposited!")

def withdraw():
    name = input("Enter Name: ")
    amount = float(input("Withdraw Amount: "))
    users.update_one({"name": name}, {"$inc": {"balance": -amount}})
    print("✅ Amount Withdrawn!")

def view_balance():
    name = input("Enter Name: ")
    user = users.find_one({"name": name})
    print(f"💰 Balance: {user['balance']}")

while True:
    print("\n1.Create  2.Deposit  3.Withdraw  4.View Balance  5.Exit")
    choice = int(input("Enter Choice: "))
    
    if choice == 1:
        create_account()
    elif choice == 2:
        deposit()
    elif choice == 3:
        withdraw()
    elif choice == 4:
        view_balance()
    else:
        break
