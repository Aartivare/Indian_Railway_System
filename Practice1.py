# 1. Take Name and Age

# user_name=input("Enter Username :")
# age = int(input("Enter Age :"))

# print(f"username:{user_name}")
# print(f"age :{age}")
# print(f"'My name is {user_name} and I am {age} years old'")

# 2. Add Two Numbers

# X=20
# Y=25
# print("ADD:",X+Y)

#3. Find Average of 3 Numbers

# x=float(input("Enter the first Number:"))
# y=float(input("Enter the Second Number:"))
# z=float(input("Enter the Third Number:"))

# average = (x+y+z)/3

# print(f"average:",average)

#4.Convert Kilometers to Meters

# kilometers= float(input("Enter the Kilometers:"))
# meters = kilometers*1000
# print(f"{kilometers} km is equal to {meters} m.")

# 5. Find Area of Square



# 6. Convert String to Integer



# 7. Find Remainder

# remainder= 12 % 2
# print("Remainder:",remainder)

# 8. Calculate Total Marks and Percentage



# 9. Convert Float to Integer

# 10. Find Datatype of Variables

# name = "Aarti"
# age  = 20
# price = 30.25

# print("The data type of the name:",type(name))
# print("The data type of the age:",type(age))
# print("The data type of the price:",type(price))

#  Print Numbers from 1 to 10

# for i in range(1,10):
#     print(i)

# Print Numbers from 10 to 1

# for i in range(-10,-1):
#     print(i)

# 13. Print Even Numbers from 1 to 20

# for i in range(1,20):
#     if i %2==0:
#         print(i)


 # 14. Print Odd Numbers from 1 to 20

# for i in range(1,20):
#     if i %2 !=0:
#         print(i)

#15.   Multiplication Table of a Number

# num = int(input("Enter Number:"))

# for i in range (1,11):
#     print(f"{num}*{i} = {num*i}")

### 16. Sum of Numbers from 1 to N


### 17. Product of Numbers from 1 to N



### 18. Factorial Using For Loop

### 19. Print Characters of a String One by One

# text = "Hello"

# for char in text:
#     print(char)

### 20. Count Vowels in a String



### 21. Find Sum of Digits

### 22. Find Largest Number in a List

# numbers=[12,25,23,100,1000]

# largest = max(numbers)
# print(largest)

### 23. Find Smallest Number in a List

# numbers =[12,15,0,2,1]
# smallest = min(numbers)
# print(smallest)


import requests
from bs4 import BeautifulSoup

# Use the specific page containing the "customers" table
url = "https://w3schools.com"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", id="customers")

if table:
    rows = table.find_all("tr")
    for row in rows:
        cells = row.find_all(["th", "td"])
        data = [cell.text.strip() for cell in cells]
        print(data)
else:
    print("Table not found.")







