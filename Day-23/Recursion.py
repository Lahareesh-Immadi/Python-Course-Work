#print n to 1 numbers
def generate(n):
    #base condition
    if n == 0:
        return
    print(n,end=" ")
    generate(n-1)#recursion call block
generate(5)    

print("\n=================================")

def generate(n):
    if n == 0:
        return
    generate(n-1)
    print(n,end=" ")
generate(5)

print("\n=================================")

#finding factorial of a number
def fact(n):
    #base condition
    if n == 1 or n == 0:
        return 1
    return n * fact(n-1)
print(fact(1))
print(fact(5))


print("\n=================================")

def natural_number_sum(n):
    if n==1 or n==0:
        return 1
    return n + natural_number_sum(n-1)
print(natural_number_sum(1))
print(natural_number_sum(5))


print("\n=================================")

def sum_of_natural_number(n):
    if n==1:
        return 1
    return n + sum_of_natural_number(n-1)
print(sum_of_natural_number(1))
print(sum_of_natural_number(6))


print("\n=================================")

#Output:
5 4 3 2 1 
=================================
1 2 3 4 5 
=================================
1
120
=================================
1
15
=================================
1
21
=================================
















