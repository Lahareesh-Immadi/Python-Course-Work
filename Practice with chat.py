a = int(input("Enter first number:"))
b = int(input("Enter second number:"))

print(a+b)
print("Sum:", a+b)

print("===============================")

s = input("Enter the String:")
rev=""
for i in range(len(s)-1,-1,-1):
    rev = rev + s[i]
print("Reverse:",rev)

print("===============================")

s = input("Enter the String:")
rev = ""
for i in range(len(s)-1,-1,-1):
    rev = rev + s[i]
if s== rev:
    print("Palindrome")
else:
    print("Not Palindrome")

print("===============================")

n = input("Enter the String:")
count= 0
for i in n:
    if i in 'aeiou':
       count += 1
print("Vowels:",count)        

print("===============================")
s = input("Enter the String:")
count =0
for i in s:
    if i.isalpha() and i.lower() not in 'aeiou':
        count+=1
print("Consonants:",count)

print("===============================")
s = input("Enter the String:")
count_upper =0
count_lower=0
for i in s:
     if i.isupper(): 
          count_upper +=1
     elif i.islower():
          count_lower +=1
print("Count Uppercase:",count_upper)
print("Count Lowercase:",count_lower)
