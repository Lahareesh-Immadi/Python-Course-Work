#1. Print Numbers in Reverse Order
n = int(input())
for i in range(n,0,-1):
    print(i,end="\n")

print("===========================")

#2. Sum of Even and Odd Numbers

n = int(input("Enter the number:"))

even_sum = 0
odd_sum = 0

print("Even Numbers:")
for i in range(1, n+1):
    if i % 2 == 0:
        print(i, end=" ")
        even_sum += i

print("\nOdd Numbers:")
for i in range(1, n+1):
    if i % 2 != 0:
        print(i, end=" ")
        odd_sum += i

print("\nEven Sum:", even_sum)
print("Odd Sum:", odd_sum)

print("===========================")

#3. Multiplication Table with Conditions
n = int(input())
for i in range(1,11):
    result= n * i
    if result % 2 == 0:
        print(result,end=" ")

print("===========================")

#4. Count Digits Greater Than 5
n = int(input())
count = 0
while n > 0:
    digit = n % 10
    if digit > 5:
        count +=1

    n = n // 10
    print("Count:",count)
        
print("===========================")

#5. Product of Digits
n = int(input("Enter a number:"))
product = 1
if n == 0:
    product = 0
else:
    while n > 0:
        digit = n % 10
        product = product * digit
        n = n // 10
print("Product of digits:",product)                

print("===========================")

#6. Check Strong Number
n = int(input())
original = n
total = 0

while n > 0:
    digit = n % 10
    fact = 1

    for i in range(1,digit + 1):
        fact = fact * i

    total = total + fact
    n = n // 10
if total == original:
       print("Strong Number")
else:
       print("Not a Strong Number")

print("===========================")

#7. Find GCD of Two Numbers
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))

while b != 0:
    rem = a % b
    a = b
    b = rem

print("GCD=",a)

print("===========================")

#8. Find LCM of Two Numbers
a = int(input("Enter the number:"))
b = int(input("Enter the number:"))

if a > b:
    lcm = a
else:
    lcm = b
    while True:
        if lcm % a == 0 and lcm % b == 0:
            break
        lcm += 1
print("LCM=",lcm)       

print("===========================")

#9. Check Perfect Number
n = int(input("Enter a number:"))
total = 0
for i in range(1,n):
    if n % i == 0:
        total+=i

if total == n:
    print("Perfect Number")
else:
    print("Not a Perfect Number:")

print("===========================")

#10. Find Prime Numbers Between Two Numbers
start = int(input("Enter starting number: "))
end = int(input("Enter ending number: "))

for num in range(start, end + 1):
    if num > 1:
        count = 0

        for i in range(1, num + 1):
            if num % i == 0:
                count += 1

        if count == 2:
            print(num, end=" ")

print("===========================")

#11. Count Uppercase and Lowercase Characters
n = input("Enter the Name:")
upper = 0
lower = 0
for i in n:
    if i.isupper():
     upper+=1
    elif i.islower():
      lower+=1
print("Uppercase:",upper)
print("Lowercase:",lower)


print("===========================")

#12. Count Vowels, Consonants, Digits and Special Characters

n = input("Enter the String: ")

vowels = 0
consonants = 0
digits = 0
special = 0

for i in n:
    if i.isalpha():
        if i.lower() in "aeiou":
            vowels += 1
        else:
            consonants += 1

    elif i.isdigit():
        digits += 1

    else:
        special += 1

print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Special:", special)

print("===========================")

#13. Reverse a String Without Slicing
n = input("Enter the String:")
rev = ""
for i in range(len(n)-1,-1,-1):
    rev=rev+n[i]
print("Reverse:",rev)    

Output:
======
5
5
4
3
2
1
===========================
Enter the number:10
Even Numbers:
2 4 6 8 10 
Odd Numbers:
1 3 5 7 9 
Even Sum: 30
Odd Sum: 25
===========================
5
10 20 30 40 50
===========================
786542
Count: 0
Count: 0
Count: 0
Count: 1
Count: 2
Count: 3
===========================
Enter a number:234
Product of digits: 24
===========================
145
Strong Number
===========================
Enter first number:12
Enter second number:18
GCD= 6
===========================
Enter the number:4
Enter the number:6
LCM= 12
===========================
Enter a number:6
Perfect Number
===========================
Enter starting number: 1
Enter ending number: 10
2 3 5 7
===========================
Enter the Name:PyThOn
Uppercase: 3
Lowercase: 3
===========================
Enter the String: Hello123@
Vowels: 2
Consonants: 3
Digits: 3
Special: 1
===========================
Enter the String:Python
Reverse: nohtyP

