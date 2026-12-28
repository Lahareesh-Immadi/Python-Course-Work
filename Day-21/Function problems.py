#Sum of two number
#function definition
def addition(x:int,y:int)->int:
    c = x+y
    return c
n1,n2 = map(int,input().split())
#function calling
res = addition(n1,n2)
print(res)

print("=========================")

#sum of three number
#function definition
def addition1(x:int,y:int,z:int)->int:
    c = x+y+z
    return c
n1,n2,n3 = map(int,input().split())
#function calling
res = addition1(n1,n2,n3)
print(res)

print("=========================")

#sum of four number
#function definition
def addition2(x:int,y:int,z:int,o:int)->int:
    c = x+y+z+o
    return c
n1,n2,n3,n4 = map(int,input().split())
#function calling
res = addition2(n1,n2,n3,n4)
print(res)

print("=========================")

#Using addition
#Default Arguments:
def addition(w,x,y=0,z=0):
    return w+x+y+z
a,b,c,d=1,2,3,4
print(addition(a,b))
print(addition(c,d))
print(addition(a,b,c,d))

print("=========================")

#multiple
def multiplication(w,x,y=1,z=1):
    return w*x*y*z
a,b,c,d=1,2,3,4
print(multiplication(a,b))
print(multiplication(b,c))
print(multiplication(c,d))

print("=========================")

#variable Length keyword arguments
#Finding one student marks percentage
def percentage (*marks, **kwargs):
    percent = sum(marks) / len(marks)
    kwargs['percentage']=percent
    return kwargs
res = percentage(89,67,87,name='ganesh',batch='PFS')
print(res)

print("=========================")

def counter(a):
    print("Before operation:",id(a))
    a.append(100)
    print("After operation:",id(x))
x=[1,2,3]
print("Outside function:",id(x))
counter(x)
print("Outer after function execution:",id(x))
print(x)

print("=========================")
#pass by value
def counter(a):
    print("Before operation:",id(a))
    a = a + 1
    print("After operation:",id(a))
    return a
x = 10
print("Outside function:",id(x))
res = counter(x)
print("Outside after function execution:",id(x))
print(x)
print(res)

print("=========================")
def counter(a):
    print("Before operation:",id(a))
    a.append(100)
    print("After operation:",id(a))
    return a
x = [1,2,3]
print("Outer function:",id(x))
counter(x)
print("Outside after function execution:",id(x))
print(x)

