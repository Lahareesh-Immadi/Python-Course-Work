#syntax:[exp for iterator in iterable if condition]

l = []
n = int(input())
for i in range(1,n+1):
    l.append(i)
print(l)

print("\n============================")

#print 1 to n number in list with list comprehension
n = int(input())
res =[i for i in range(1,n+1)]
print(res)

print("\n============================")
#single dice combination
res = [x for x in range(1,7)]
print(res)

print("\n============================")
#first n even number
n = int(input())
res = [x for x in range(2 * n) if x %2==0]
print(res)

print("\n============================")
n = int(input())
res = [x*2 for x in range(n)]
print(res)

print("\n============================")
#first n odd number
n = int(input())
res = [x*2+1 for x in range(n)]
print(res)

print("\n============================")
#find the odd numbers from list using list Comprehension
lst = list(map(int,input().split()))
res = [x for x in lst if x%2]
print(res)

print("\n============================")
if -1:
    print("Hello")
else:
    print("Hi")
    
print("\n============================")
#return all list of number into, 1 if  number is odd,else 1 
lst = list(map(int,input().split()))
res = [1 if x%2 else 0 for x in lst]
print(res)

print("\n============================")
#two dices combination
res = [(x,y) for x in range(1,7) for y in range(1,7)]
print(res)

print("\n============================")
#return two dice combinations if any one dice face in 4
res = [(x,y) for x in range(1,7) for y in range(1,7)if x==4 or y==4]
print(res)

print("\n============================")

#return two dice combination if sum of dices values is odd
res = [(x,y) for x in range(1,7) for y in range(1,7) if(x+y)%2]
print(res)

print("\n============================")
#return the 1 if sum of dice is odd else 0
res = [1 if (x+y) %2 else 0 for x in range(1,7) for y in range(1,7)]
print(res)

print("\n============================")
#SET Comprehension
print({x for x in range(1,10)})

print("\n============================")
#Dictionary comprehension
print({x:x**2 for x in range(1,10)})

print("\n============================")
#tuple Comprehension
print(tuple(x for x in range(1,10)))

print("\n============================")
#Generators
def generate_values(n):
    n = n + 1
    yield n
    n = n + 2
    yield n
    n = n + 3
    yield n
obj = generate_values(10)
print(obj)
print(next(obj))
print(next(obj))
print(next(obj))

#output:
10
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

============================
10
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

============================
[1, 2, 3, 4, 5, 6]

============================
20
[0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36, 38]

============================
10
[0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

============================
10
[1, 3, 5, 7, 9, 11, 13, 15, 17, 19]

============================
1 2 3 4
[1, 3]

============================
Hello

============================
1 2 3 4 5 6 7 8 9 10
[1, 0, 1, 0, 1, 0, 1, 0, 1, 0]

============================
[(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (1, 6), (2, 1), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6), (3, 1), (3, 2), (3, 3), (3, 4), (3, 5), (3, 6), (4, 1), (4, 2), (4, 3), (4, 4), (4, 5), (4, 6), (5, 1), (5, 2), (5, 3), (5, 4), (5, 5), (5, 6), (6, 1), (6, 2), (6, 3), (6, 4), (6, 5), (6, 6)]

============================
[(1, 4), (2, 4), (3, 4), (4, 1), (4, 2), (4, 3), (4, 4), (4, 5), (4, 6), (5, 4), (6, 4)]

============================
[(1, 2), (1, 4), (1, 6), (2, 1), (2, 3), (2, 5), (3, 2), (3, 4), (3, 6), (4, 1), (4, 3), (4, 5), (5, 2), (5, 4), (5, 6), (6, 1), (6, 3), (6, 5)]

============================
[0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0]

============================
{1, 2, 3, 4, 5, 6, 7, 8, 9}

============================
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64, 9: 81}

============================
(1, 2, 3, 4, 5, 6, 7, 8, 9)

============================
<generator object generate_values at 0x00000239D6AC7700>
11
13
16

