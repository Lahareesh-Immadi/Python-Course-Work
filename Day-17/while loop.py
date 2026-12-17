#using while loop
#print 1 to n numbers
n = int(input())
i=1
while i<=n:
    print(i,end="\n")
    i+=1

print("===========================")

#print even numbers between 2 to n
n = int(input())
i=2
while i<=n:
    print(i,end="\n")
    i+=2

print("===========================")

#print odd number between 1 to n
n = int(input())
i=1
while i<=n:
    print(i,end="\n")
    i+=2

print("===========================")

#length of the character
num = int(input())
print(len(str(num)))

print("===========================")

#count total digit in a number
num = int(input())
count = 0
while num !=0:
    last_digti=num % 10
    num = num // 10
    count +=1
print(count)

print("===========================")

#sum of digit
num = int(input())
count =0
while num !=0:
    last_digit=num % 10
    num = num // 10
    count +=last_digit
print(count)    

print("===========================")

num = int(input())
rev=0
temp = num
while num !=0:
    last_digit=num % 10
    num = num // 10
    rev = rev * 10 + last_digit
print(rev)
print(num)

print("===========================")

num = int(input())
rev = 0
temp = num
while num !=0:
    last_digit = num % 10
    num = num // 10
    rev = rev * 10 + last_digit
print(rev)
if temp==rev:
    print("Palindrome")
else:
    print("Not Palindrome")
    
