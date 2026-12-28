#User defined functions
#The user defined functions are classified into following was  based on parameters are result
#1.Without parameter and without return
#2.Without parameter and with return
#3.with parameter and without return
#4.With parameter and with return
print("================================")

#4.with parameter and with return
#check weather the number is even or odd
#function defination block
def even_or_odd(num:int)->str:
    if num % 2 == 0:
        return "even"
        print("Hi")
    else:
        return "odd"
        print("hello")
#function calling block
res = even_or_odd(10)
print(res)
print(even_or_odd(11))

print("================================")

#sum_of_two_number
#function defination block
def addition(x:int,y:int)->int:
    c = x+y
    return c
n1,n2 = map(int,input().split())
#function calling block
res = addition(n1,n2)
print(res)

print("================================")

#function defination block
def division(x:int,y:int):
    if y!=0:
        return x/y
    else:
        return "Zero Division not possible"
n1,n2 = map(int,input().split())
res = division(n1,n2)
print(res)

print("================================")

#2.without parameter and with return
def addition():
    x = 20
    y = 5
    return x+y
res = addition()
print(res)


print("================================")

#1.without parameter and without return
def addition():
    x=2
    y=5
res = addition()
print(res)

print("================================")

#Type of Arguments:
#1.Positional Arguments:The arguments value will assign to parameter as the arguments position order
#function defination
def sub(x,y):
    return x-y
#function calling
a,b=10,5
print(sub(a,b))
print(sub(b,a))

print("================================")

#2.Keyword Arguments:The arguments are passes Long with Parameter name
#function defination
def sub(x,y):
    return x-y
#function calling
a,b=10,5
print(sub(x=a,y=b))
print(sub(y=b,x=a))

print("================================")

#check weather the number is prime number or not
def prime_checker(num):
    for i in range(2,num//2+1):
        if num % i == 0:
            return "Not Prime"
    return "Prime"
print(prime_checker(11))

print("================================")
def addition2(x:int,y:int)->int:
    c=x+y
    return c
n1,n2 = map(int,input().split())
res = addition2(n1,n2)
print(res)
print("================================")
def addition3(x:int,y:int,z:int)->int:
    c = x+y+z
    return c
n1,n2,n3 = map(int,input().split())
res = addition3(n1,n2,n3)
print(res)
print("================================")
