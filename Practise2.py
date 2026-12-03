# Taking inputs of different data types

# Name =input("Enter your name: ")
# Age = int(input("Enter your age: "))
# Height = float(input("Enter your height: "))
# is_available = True
# Order_id = input([1254,465.985,586,982])

# print("Name :",Name)
# print("Age:",Age)
# print("Height : ",Height)
# print("IS Available:",is_available)
# print("Order_id:",Order_id)

# print("The datatype of name: ",type(Name))
# print("The datatype of Age : ",type(Age))
# print("The datatype of height:",type(Height))
# print("The datatype of Is available:",type(is_available))
# print("The datatype of Order_id :",type(Order_id))


# Write a program to check whether a person is eligible for voting or not.(accept age from user)

# age = int(input("Enter your Age :"))
# if age >= 18:
#     print("You are Eligible to vote !!!")
# else:
#     print("You are not Eligible to vote!!!")

# Write a program that takes a temperature in Celsius and prints: Freezing if temperature < 0 Cold if 0 ≤ temperature <15 Warm if 15 ≤ temperature < 30 Hot if temperature ≥ 30

# temp = float(input("Enter temperature in Celsius: "))

# if temp < 0:
#     print("Freezing")
# elif temp < 15:
#     print("Cold")
# elif temp < 30:
#     print("Warm")
# else:
#     print("Hot")


#all conditional statements 
# 1.The if Statement:
# temp = 30

# if temp >=30:
#     print("It's a hot day")

# 2.The if-else Statement

# age = 18
# if age  <18:
#     print("You are Eligible for Vote !!!")
# else:
#     print("You are not  Eligible for Vote !!!")

# 3. The if-elif-else Ladder

# marks = 50

# if marks >= 90:
#     print("Grade: A")
# elif marks >= 75:
#     print("Grade: B")
# elif marks >= 60:
#     print("Grade: C")
# else:
#     print("Grade: F")

# has_ticket = True
# has_id = True

# if has_ticket:
#     if has_id:
#         print("Welcome to the concert!")
#     else:
#         print("You need to show your ID.")
# else:
#     print("Please buy a ticket first.")





class LoginSystem:
    def __init__(self):
        # Store users as {username: password}
        self.users = {"admin": "1234"}
        self.attempts = 0
        self.is_locked = False

    def register(self, username, password):
        if username in self.users:
            print("Error: Username already exists!")
        else:
            self.users[username] = password
            print(f"User '{username}' registered successfully!")

    def login(self, username, password):
        # Scenario 1: Account is locked
        if self.is_locked:
            print("Account Locked! Too many wrong attempts.")
            return

        # Scenario 2: User does not exist
        if username not in self.users:
            print("Login Failed: User not found.")
            return

        # Scenario 3: Correct password
        if self.users[username] == password:
            print(f"Success! Welcome, {username}.")
            self.attempts = 0  # Reset attempts
        
        # Scenario 4: Wrong password
        else:
            self.attempts += 1
            print(f"Wrong password! Attempt {self.attempts} of 3.")
            
            if self.attempts >= 3:
                self.is_locked = True
                print("Account has been LOCKED.")


# --- Testing the Login Scenarios ---
app = LoginSystem()

# 1. Register a new user
app.register("john", "pass123")

# 2. Try logging in with a non-existent user
app.login("mike", "0000")

# 3. Try logging in with the wrong password 3 times (triggers lockout)
app.login("john", "wrong1")
app.login("john", "wrong2")
app.login("john", "wrong3")

# 4. Try logging in with the right password AFTER being locked out
app.login("john", "pass123")



