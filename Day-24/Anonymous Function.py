s = lambda n:n*n
print(s(5))

print("\n========================")

#check weather the number is even or odd using anonymous function
num = int(input("Enter the number:"))
even_or_odd=lambda n:'even' if n%2==0 else 'odd'
print(even_or_odd(num))

print("\n========================")

#check weather the number is +ve, -ve or zero using anonymous function
checker = lambda x:"-ve" if x < 0 else('zero' if x == 0 else '+ve')
print(checker(3))
print(checker(0))
print(checker(-1))


print("\n========================")
#find the square of a number rise list of elements

lst = list(map(int,input().split()))
square = lambda x:x**2
res = map(square,lst)
print(res)
print(list(res))

print("\n========================")

#check weather the even or odd
def func(n):
    return n % 2
lst=list(map(int,input().split()))
res = map(func,lst)
print(list(res))

print("\n========================")

#find the even number from list of number
lst = list(map(int,input().split()))
res  =list(filter(lambda x:1 if x%2==0 else None,lst))
print(res)

print("\n========================")

#sorted(reverse=False):it returns the new list of elements with sorted order
lst = [3,3,52,6,365,743,5,6]
l = sorted(lst)
print(lst,l)

print("\n========================")

#enumurate(iterable):it list of tuple index  and element
l = 10,20,30,40,50
print(list(enumerate(l)))

print("\n========================")
l = 10,20,30,40,50
for ind,val in enumerate(l):
    print(ind,"-",val)

print("\n========================")
#Below functions returns as string datatype

n =4
print(bin(n))
print(bin(n)[2:])
print(oct(n))
print(oct(n)[2:])
print(hex(n))
print(hex(n)[2:])

#output:
25

========================
Enter the number:2
even

========================
+ve
zero
-ve

========================
1 2 3 4
<map object at 0x0000018B46AD7D00>
[1, 4, 9, 16]

========================
1 2 3 4 5
[1, 0, 1, 0, 1]

========================
1 2 3 4
[2, 4]

========================
[3, 3, 52, 6, 365, 743, 5, 6] [3, 3, 5, 6, 6, 52, 365, 743]

========================
[(0, 10), (1, 20), (2, 30), (3, 40), (4, 50)]

========================
0 - 10
1 - 20
2 - 30
3 - 40
4 - 50

========================
0b100
100
0o4
4
0x4
4
