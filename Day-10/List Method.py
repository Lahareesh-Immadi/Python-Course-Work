#List Operations
#1.List concatination
#2.List Repetation
l1 = [1,2,3,4]
l2 = [4,5,6]
print(l1+l2)
print(l2+l1)

#2.List repetation using '*' operator
l1 = [1,2,3,4]
print(l1 * 3)
print([0] * 10)
print(l1 * 10)

print("===================================")

#List mutable
l = [1,2,3,4]
l[0] = 100
print(l)

print("===================================")

###List Methods
#Element Adding Method
#append(ele) & insert(pos,ele) & extend(list)

lst = [1,2,3,4]
lst.append(100)
print(lst)
lst.append([10,20,30])
print(lst)
lst.insert(0,200)
print(lst)
lst.insert(10,1000)
print(lst)
lst.insert(9,400)
print(lst)
lst.extend(['a','b','c'])
print(lst)

print("===================================")

#Element removing method
#remove(ele) & pop(pos)
lst = [1,2,3,4,2]
lst.remove(2)
print(lst)
#lst.remove(100)ValueError: list.remove(x): x not in list
#print(lst)
lst.pop(1)
print(lst)

print("===================================")

lst = [1,2,3,4,2]
val = lst.pop(0)
print(lst.pop(0),lst)
print(lst.pop(-1),lst)

print("===================================")

#index finding method
#index(ele)
lst = [10,20,30,1,2,3,20]
ind = lst.index(20)
print(ind)
print(lst.index(20,3))
print(lst.index(20,-1))
print(lst.index(30,2))
print(lst.index(10,0))

print("===================================")

#Count frequence of element
#Count(ele)
lst = [1,2,4,4,4,3,2]
print(lst.count(4))
print(lst.count(2))
print(lst.count(3))
print(lst.count(1))
print(lst.count(5))#0

print("===================================")

#Sorting list elements
lst = [10,2,4,53,5,6]
lst.sort()
print(lst)

print("===================================")

#Sorting List Element
#sort(reverse=False):
lst = [10,2,4,53,5,6]
lst.sort(reverse=True)
print(lst)

print("===================================")

lst = [10,2,4,53,5,6,'Shiva','ganesh']
#lst.sort(reverse=True)TypeError: '<' not supported between instances of 'int' and 'str'
#print(lst)

print("===================================")

lst = [10,2,4,53,5,6,2.5,4.5]
lst.sort(reverse=True)
print(lst)

print("===================================")

lst = ['shiva','Ganesh','Sai','ram']
lst.sort(reverse=True)
print(lst)

print("===================================")

#Build in function
#len() , min(), max(),sum()
lst = [20,304,34,65,35]
print(len(lst),min(lst),max(lst),sum(lst))

print("===================================")
#find maximun element in list
lst = [1,2,4,5,3]
print(max(lst))
print(min(lst))

print("===================================")
# find second maximum element and second minimum in lst
lst = [1,2,4,5,3]
lst.sort()
print("Second Maximum:",lst[-2])
print("Second Minimum:",lst[1])

print("===================================")
#reading list of integer from user
lst = list(map(int,input().split(',')))
print(type(lst),lst)
#1 , 2 , 3
#<class 'list'> [1, 2, 3]
