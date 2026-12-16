num = list(map(int,input("Enter the number:").split()))

evens = []
odds = []
for i in num:
    if i % 2 == 0:
        evens.append(i)
    else:
        odds.append(i)
print("Even number:",evens)
print("Odd number:",odds)

print("================================================")

n = int(input())

for x in range(1,11):
    print(f"{n}*{x}={x*n}")

print("================================================")

n = int(input())
factors=[]
for i in range(1,n+1):
    if n%i==0:
        factors.append(i)
print(factors)        


print("================================================")
#finding DCM
n1 = int(input())
n2 = int(input())
#finding n1 factors
factors1=set()
for i in range(1,n1+1):
    if n1 % i == 0:
        factors1.add(i)
#finding n2 factors
factors2=set()
for i in range(1,n2+1):
    if n2 % i == 0:
        factors2.add(i)
print(factors1,factors2)
#finding common factors
common_factors=factors1&factors2
print(common_factors)
print(max(common_factors))
