#1.
n = int(input())
if n>=1:
    print("positive")
elif n<=-1:
    print("negative")
else:
    print("Zero")

print("====================================")

#Conditional statement in python
#2.
n = int(input())

if n%2==0:
    print("even")
else:
    print("odd")

    
print("====================================")

#3.Voting Eligibility Checker

age = int(input("Enter your Age:"))
if age>=18:
    print("person is eligible for vote")
else:
    print("person is not eligible for vote")
    
  
print("====================================")

#4. Student Grade Calculation System
Student = input("Enter the Student Name:")
marks   = int(input("Enter your marks:"))
max = int(input())
percentage = marks/max*100
if marks >= 90:
    print("Grade A")
elif marks >=80 and marks <=90:
    print("Grade B")
elif marks >=70 and marks <=80:
    print("Grade C")
elif marks >=60 and marks <=70:
    print("Grade D")
elif marks >=40 and marks <=60:
    print("Grade E")
else:
    print("Fail")
print(percentage)

print("====================================")


customer = input("Enter the Customer name:")
customer_id = int(input("Enter the customer Id:"))
unit = int(input("Enter the units:"))

if unit <= 100:
    total = unit * 2
elif unit<=200:
    total = (100*2) + (unit - 100) * 3
elif unit <=300:
    total = (100*2) + (100*3) + (unit-200) * 5
else:
    total = (100*2) + (100*3) + (100*5) + (unit-300) * 7
print(f"Customer Name:{customer}")
print(f"Customer ID:{customer_id}")
print(f"Units Consumed:{unit}")
print(f"Total Electricity Bill:₹{total}:")


#output:
5
positive
====================================
2
even
====================================
Enter your Age:80
person is eligible for vote
====================================
Enter the Student Name:shiva
Enter your marks:90
100
Grade A
90.0
====================================
Enter the Customer name:shiva
Enter the customer Id:101
Enter the units:2
Customer Name:shiva
Customer ID:101
Units Consumed:2
Total Electricity Bill:₹4:

