
# # For LOOP

# # for i in range(0,11):
# #     print(i)

# # for i in range(0,21):
# #     if i %2==0:
# #         print(i)

# # for i in range(0,21):
# #     if i %2!=0:
# #         print(i) 

# # num =5 

# # for i in range(1,11):
# #     print(num, "x", i, "=", num*i)

# # total =0

# # for i in range(1,11):
# #     total = total + 1

# # print("Total:", total)

# # num = 5
# # fact = 1

# # for i in  range(1, num + 1):
# #     fact = fact* i

# # print("Factorial:", fact)


# # chars= "Python"

# # for char in chars:
# #     print(char)

# # names = ["Aarti","Suraj","Tejas","OM","Yash","Yash"]

# # for name in names:
# #     print(name)


# # num =[10,30,20,45,200,60,202,756]

# # largest = num[0]

# # for i in num:
# #     if i > largest:
# #         largest=i
# # print("The Largest number:", largest)

# # text = "python programming"
# # count = 0

# # for char in text:
# #     if char in "aeiou":
# #         count +=1

# # print("Number of Vowels:", count)

# #While LOOP

# # i = 1

# while i <=10:
#     print(i)
#     i+=1

# i = 1

# total = 0

# while i <=10:
#     total += i
#     i+=1

# print("Total :" ,total)

# num  = 12345
# reverse = 0

# while num >0 :
#     digit = num % 10
#     reverse = reverse * 10 + digit 
#     num //= 10
# print("Reverse number:",reverse)


# num = 123456

# count = 0

# while num >  0:
#     num //= 10
#     count += 1

# # print("The number of digits:", count)

# # correct_number = 4

# # guess = int(input("Enter a number:"))

# # while guess != correct_number:
# #     print("Wrong Number!!")

# #     guess = int(input("Enter a number" ))

# # print("Correct Guess!!")


# # Loop Control statements

# # for i in range(20):
# #     if i ==12:
# #         break
# #     print(i)

# # to skip any value  
# for i in range(20):
#     if i ==12:
#         continue
#     print(i)

# # Defining variale for indian railway system  
# train_name= "Rajdhani Express"
# train_number = 12301
# ticket_price = 2450.50
# is_ac_available =True
# seat_numbers = [1,2,3,4,5]

# print("Train Name :" ,train_name)
# print("Train Number :", train_number)
# print("Train Price :", ticket_price)
# print("AC Availability :", is_ac_available)
# print("Seat numbers :", seat_numbers)




# print("The data type of train_name:", type(train_name))
# print("The data type of train_number:", type(train_number))
# print("The data type of ticket_price:", type(ticket_price))
# print("The data type of is_ac_available:", type(is_ac_available))
# print("The data type of seat_numbers:", type(seat_numbers))


# print(" === Indian Railway Booking System ===")
# passenger_name=input("Enter passenger Name :")
# age = int(input("Enter Age:"))
# destination= input("Enter Destination:")

# print("\n=== Booking details ===")
# print(f"passenger:{passenger_name}")
# print(f"age:{age}")
# print(f"destination:{destination}")
# print("Booking Confirmed")

# base_price = 1500
# service_charge =100
# total_price= base_price + service_charge

# print(f"Base price: ₹{base_price}")
# print(f"Service Charge : ₹{service_charge}")
# print(f"Total Price : ₹{total_price}")

# passenger_age=25
# senior_citizen_age = 60
# is_senior = passenger_age>= senior_citizen_age

# print(f"\nIs passenger senior citizen? {is_senior}")

# has_ticket =True
# has_id_proof =True
# can_board= has_ticket and  has_id_proof

# print(f"can board Train?{can_board}")


# age = int(input("Enter Passenger age :"))

# if age < 5:
#     price = 0
#     category= "Infant (Free)"
# elif age < 12: 
#     price = 750
#     category = "child (50 % Discount)"
# elif age >= 60:
#     price = 1200
#     category=" Senior Citizen {20% Discount }"
# else:
#     price = 1500
#     category = "adult"

# print(f"Category:{category}")
# print(f"Ticke Price:{price}")


# trains =[
#     {"name":"Rajdhani Express",
#      "number": 12301,
#      "destination":"New Delhi"},
#     {"name":"Shatabi Expres",
#     "number": 12001,
#     "destination":"Chennai"} ,
#      {"name":"Duronto Express",
#     "number": 12291,
#     "destination":"Mumbai"}
# ]

# print("Available Trains: ")
# for train in trains :
#     print(f"{train['number']} - {train['name']} to {train['destination']}")




# def greet():
#     print("Hello Mister/Miss!!")
# greet()

# def greet():
#     name=input("Enter your name!:")
#     print(f"Hello! {name} !How are you?")
# greet()

# def greet(name):
#     print(f"Hello! {name}! How are you?")
# # greet("Venna")

# def greet(name="Guest"):
#     print(f"Hello!{name}! How are you?")
# greet("Aarti")


# def welcome():
#     print("Welcome to the professional Course!!")
#     print("Lets Learn Data Science !!")

# welcome()

# def age_verification():
#     age = int(input("Enter you age:  "))

#     if age >=18:
#         print("Applicable for the License !!")
#     else:
#         print("Try again Next Time")

# age_verification()


# def login(user_name):
#     password=input("Enter your Password:")
#     while password!= "Aarti0000":
#         print("Wrong Password")
#         password= input("Enter your Password: ")
        
#     else:
#         print(f"Hello!{user_name}")
# login("Aarti")

# def add(a,b):
#     return a+b

# def multiply(x,y):
#     print(x*y)

# add(2,3)
# multiply(2,3)

# print("ADD: ", add(2,3))
# print("Multiply :",multiply(2,3))

# def student(name,age):
#     print(f"{name} is {age} years old!")

# student(age=27,name="Aarti")


# def total_score(*marks):
#     print("Marks :",marks)
#     print("Total Score:", sum(marks))
#     import  numpy as np
#     print("Percentage :", np.mean(marks))
# total_score(85,97,99)


# def employee_details(**details):
#     for key, value in details.items():
#         print(key,":", value)

# employee_details(
#     Emp_name = "Aarti",
#     Age= 27,
#     Department= "IT",
#     Salary="10k"

# )


# # List 

# states = ["Maharashtra","Kerala","Punjab","Tamil Nadu","Gujarat"]

# print("Original List:",states)

# # Add Elements 
# states.append("Karnataka")
# states.insert(2,"Rajasthan")        #insert at index 
# print("After Append & Insert :", states)


# #Extend With another list 

# states.extend(["Goa","Bihar"])
# print("After Extend :",states)

# # Remove elements

# states.remove("Punjab")   # remove Specifuc element 
# popped = states.pop()           #remove last element 
# print("Removed Element:", popped)
# print("After Remove & Pop:",states)

# # sorting & reversing

# states.sort()
# print("Sorted List:",states)
# states.reverse()
# print("Reversed List:",states)

# # index & count

# print("Index of Kerala :",states.index("Kerala"))
# print("Count of Kerala :",states.count("Kerala"))


# # Copy & Clear  

# copy_states=states.copy()
# print("Copied List:",copy_states)
# states.clear()
# print("Cleared List:",states)


# # TUPLE 
# cities =("Mumbai","Delhi","Bengaluru","Chennai","Kolkata","Mumbai")

# print("Tuple:", cities)

# # count
# print("Count  of Mumbai:",cities.count("Mumbai"))

# #Index
# print("Index of Chennai:", cities.index("Chennai"))


# # Length 
# print("Length :", len(cities))

# #Mmebership
# print("Delhi in Tuple?:","Delhi" in cities)

# # min and max (alphabetical )
# print("Min :",min(cities))
# print("Max :",max(cities))


# Dictionary  

# capitals = {
#     "Maharashtra": "Mumbai",
#     "Kerala" : "Thiruvananthapuram",
#     "Tamil Nadu": "Chennai",
#     "Gujarat": "Gandhinagar"
# }

# print("Dictionary:",capitals)

# # Get & Access
# print("Capital of Kerala :", capitals.get("Kerala"))

# # Key, values .Items
# print("States :", capitals.keys())
# print("Capitals :",capitals.values())
# print("Pairs : ", capitals.items())

# #Update & add

# capitals.update({"Karnataka": "Bengaluru"})
# capitals["Pujab"]:"Chandigarh"
# print("After Update : ", capitals)

# # remove
# capitals.pop("Tamil Nadu")        # remove the keys 
# capitals.popitem()                 # remove the last inserted 
# print("After Pop & Popitems:",capitals)

# # Copy and clear  
# copy_caps = capitals.copy()
# capitals.clear()
# print("Copied:", copy_caps)
# print("Cleared:", capitals)

# Set  

# languages= {"Hindi","English","Marathi","Tamil","Telugu"}
# print("Original Set :",languages)

# # add & Remove  
# languages.add("Gujarati")
# languages.discard("English")
# print("After add & Discard:", languages)

# # remove (Error if not present )
# languages.remove("Hindi")

# # set operations
# south = {"Tamil","Telugu","Kannada"}
# print("Union:", languages.union(south))
# print("Intersection:",languages.intersection(south))
# print("Difference:", languages.difference(south))
# print("Symmetric Difference:",languages.symmetric_difference(south))

# #copy & clear
# copy_lang =languages.copy()
# languages.clear()
# print("Coipied:",copy_lang)
# print("Cleared:",languages)

# String 

# movie = "Sholay is a Classic Bollywood Movie"

# print("Original:",movie)

# # case
# print(movie.upper())
# print(movie.lower())
# print(movie.title())
# print(movie.capitalize())
# print(movie.swapcase())

# # check
# print(movie.startswith("Sholay"))
# print(movie.endswith("Movie"))
# print("Is Alpha?",movie.isalpha())     # spaces break alpha
# print("Is Digit?",movie.isdigit())

# # find and replace  
# print("Find 'Classic:'",movie.find("Classic"))
# print(movie.replace("Classic","Legendary"))

# # Split & Join 
# Words = movie.split()
# print("Split:",Words)
# joined = "-".join(Words)
# print("Joined:",joined)

# # Strip
# line = "  Jai Hind   "

# print("Stripped :",line.strip())
# print("left Strip:",line.lstrip())
# print("Right Strip:",line.rstrip())

# # COunt & Index
# print("Count of 'o':",movie.count("o"))
# print("Index of 'Bollywood':",movie.index("Bollywood"))

# #Length
# print("Length:", len(movie))

# Date and Time Functions  

import datetime

# Current date & Time 
# now = datetime.datetime.now()
# print("Now:",now)

# # Today 
# today = datetime.date.today()
# print("Today:",today)

# # Specific date (Republic day)
# republic_day = datetime.date(1950,1,26)
# print("Republic day:",republic_day.strftime("%d-%B-%Y"))

# # Time Difference
# diff= today-republic_day
# print("Days  since Republic Day:",diff.days)

# # Current components  
# print("Year:", now.year)
# print("Month:",now.month)
# print("Day:",now.day)
# print("Hour:",now.hour)
# print("Minute:",now.minute)
# print("Second:",now.second)


# # Create a time object  
# t = datetime.time(10,30,15)
# print("Custom time :", t)

# # combine date & time
# dt =datetime.datetime.combine(today,t)
# print("Combined DateTime :",dt)

# #Formattimng 
# print("Formatted :", now.strftime("%A, %d %B %Y, %I:%M: %p"))


# class myclass:
#     total_students = 6

#     def __init__(self,name,age):
#         self.name =name
#         self.age =age
#     def info(self):
#         print(f"{self.name} is {self.age}years old!")
# std1=myclass("Venna",27)
# std2=myclass("Aarti",28)

# print(std1.age)
# print(std2.name)
# print(std1.info())
# print(std2.total_students)
# print(std1.total_students)
# print(myclass.total_students)


# Exception Handling: 

# class InvalidAgeError(Exception):
#     pass
# def register_voter(age):
#     if age < 18:
#         raise InvalidAgeError("Age must be 18 or above to register ")
#     print("Voter registered successfully ")

# try:
#     register_voter(15)
# except InvalidAgeError as e :
#     print("Registration Failed:",e)


# class NegativeValueError(Exception):
#     def __init__(self,value,message= "Negative values are not allowed "):
#         self.value=value
#         self.message=message
#         super().__init__(f"{message}:{value}")

# def square_root(x):
#         if x <0:
#             raise NegativeValueError(x)
#         return x **0.5

# try:
#         result =square_root(-25)
# except NegativeValueError as e:
#         print(f"Error:{e},Value:{e.value}")




# class InvalidNameLimitError(Exception):
#     pass
# def Name_Limit(name):
#     if len(name) >25:
#          raise InvalidNameLimitError("Name limit should be less than 25 ")
#     print("Name Successfully added ")

# try:
#     Name_Limit("AartiVare")
# except InvalidNameLimitError as e:
#     print("Name Limit Exceeded:",e)


# class BankingError(Exception):
#     pass

# class InsufficientFundsError(BankingError):
#     def __init__(self,balance,withdraw_amount):
#         self.balance =balance
#         self.withdraw_amount = withdraw_amount
#         super().__init__(f"Balance:₹{balance},Withdrawal:₹{withdraw_amount}")

# class InvalidAccountError(BankingError):
#     pass

# def withdraw(balance,amount):
#     if balance<amount:
#         raise InsufficientFundsError(balance,amount)
#     print("Withdrawal Successful")

# try:
#     withdraw(500,2000)
# except BankingError as e:
#     print("Bank Error :",e)


# class DatavalidationError(Exception):
#     pass
# def convert_data(value):
#     try:
#         return int(value)
#     except ValueError as e:
#         raise DatavalidationError("Conversion failed") from e 

# try:
#     convert_data("abc")
# except DatavalidationError as e :
#     print("Custom Exception:",e)
#     print("Original Cause:",e.__cause__)


# import logging

# logging.basicConfig(level=logging.ERROR)

# class FileProcessingError(Exception):
#     def __init__(self, filename,msg):
#         self.filename =filename
#         super().__init__(f"{msg} |  File:{filename}")

# def process_file(name):
#     try:
#         with open(name,'r') as f:
#             return f.read()
#     except FileNotFoundError as e :
#         logging.error(f"File not found:{name}")
#         raise FileProcessingError(name,"Unable to process file") from e 

# try:
#     process_file("data.txt")
# except FileProcessingError as e: 
#     print("Caught Custom exception:",e)


# class EcommerceError(Exception): pass
# class PaymentFailedError(EcommerceError): pass
# class OutOfStockError(EcommerceError):pass
# class InvalidCouponError(EcommerceError): pass

# def place_order(item,stock,coupon=None):
#     if stock <=0:
#         raise OutOfStockError(f"{item} is out of stock")
#     if coupon and coupon!="Discount50":
#         raise InvalidCouponError(f"Coupon {coupon} is invalid")
#     if not process_payment():
#         raise PaymentFailedError("Payment could not be completed")
#     print("Order Placed Successfully")

# def process_payment():
#     import random
#     return random.choice([True,False])

# try:
#     place_order("Laptop",stock=10,coupon="SAVE20")
# except EcommerceError as e :
#     print("Order Error",e)

class ValidationError(Exception): pass
class MissingFieldError(Exception): pass
class InvalidEmailError(Exception): pass

def validate_user(user):
    errors=[]
    if not user.get("name"):
        errors.append(MissingFieldError("Missing Name "))
    if "@" not in user.get("email",""):
        errors.append(InvalidEmailError("Invalid Email Format"))
    if errors:
        raise ExceptionGroup("Validation failed",errors)

try:
    validate_user({"email":"userexample.com"})
except* MissingFieldError as e:
    print("Missing Field Errors:",e)
except* InvalidEmailError as e :
    print("Invalid email Errors:",e )