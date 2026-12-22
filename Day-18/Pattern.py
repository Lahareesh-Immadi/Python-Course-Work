#two dices the combinations
for i in range(1,7):
    for j in range(1,7):
        print((i,j),end=" ")
    print()   

print("========================")

#two dices the combinations in reverse
for i in range(6,0,-1):
    for j in range(6,0,-1):
        print((i,j),end=" ")
    print()

print("========================")

#square '*' pattern

n = 5
for i in range(n):
    for j in range(n):
        print('*',end=" ")
    print()    
 
 
print("========================")

n = 5
for i in range(n):
    for j in range(n):
        print('1',end=" ")
    print()
    
print("========================")

n = 5
k = 1
for i in range(n):
    for j in range(n):
        print(k,end="\t")
        k+=1
    print()    

print("========================")
n = 5
k = n ** 2
for i in range(n):
    for j in range(n):
        print(k,end="\t")
        k-=1
    print()
      
print("========================")

n = 5
for i in range(n):
    for j in range(n):
        print(i+1,end=" ")
    print()

print("========================")

n = 5
for i in range(n):
    for j in range(n):
        print(j+1,end=" ")
    print()

print("========================")
   
n = 5
for i in range(n):
    for j in range(n):
        print((i+j)%2,end=" ")
    print()

print("========================")
n =5
for i in range(n):
    for j in range(n):
      if i>=j:  
        print("*",end=" ")
      else:
           print("",end="")
    print()
     
print("========================")

n =5
for i in range(n):
    for j in range(n):
        if i<=j:
            print("*",end=" ")
        else:
             print("",end="")
    print()
print("========================")

n = 5
for i in range(n):
    for j in range(n):
        if i==0 or i == n-1 or j == 0 or j == n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()        
print("========================")

n = 5
for i in range(n):
    for j in range(n):
        if j==0 or i == n-1 or i == j:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()
print("========================")

n=5
for i in range(n):
    for j in range(n):
        if j==0 or j == n-1 or j==i:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    print()        
            
print("========================")

n=5
for i in range(n):
    for j in range(n-i-1):
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*",end=" ")
    print()
    
print("========================")
    
n =5
for i in range(n):
    for j in range(n-i-1):
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*",end=" ")
    print()
for i in range(n-2,-1,-1):
    for j in range(n-i-1):
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*",end=" ")
    print()    

print("========================")

n =5
for i in range(n):
    for j in range(n-i-1):
        print(" ",end=" ")
    for k in range(2*i+1):
        print("*",end=" ")
    for j in range(n-i-1):
        print(" ",end=" ")    
    print()
for i in range(n-2,-1,-1):
    for j in range(n-i-1):
       print(" ",end=" ")
    for k in range(2*i+1):
        print("*",end=" ")
    for j in range(n-i-1):
        print(" ",end=" ")        
    print()   
