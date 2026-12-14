#set characteristics
#unorderdcollection
#set elements are unique
s = {20,3,34,25,65,4,'hello','hi',1,1,1}
print(s)
print(type(s))

print("==================================")

print(hash(65),hash(1),hash(20))
print(hash('hello'))
print(hash('hi'))

print("==================================")

#set doesn't support indexing
s = {1,4.4,343,'hi','hello','shiva'}
#print(s[0])TypeError: 'set' object is not subscriptable

print("==================================")

#set doesn't support list
#s = {1,4.4,343,'hi','hello','shiva',[1,2,3]}
#print(s) TypeError: cannot use 'list' as a set element (unhashable type: 'list')

print("==================================")

s = {1,5,3,4,7}
print(s)
s.add(10)
s.add(5)
print(s)
s.update({1,2,3,4,5,6,7,8,9})
print(s)

print("==================================")

s = {1,5,3,4,7}
s.remove(7)
print(s)
#s.remove(10)#keyError
s.discard(5)
s.discard(10)#here 10 not exists in set,so discard not raises any error
print(s)
print(s.pop())
print(s)
s.clear()#it remove all elements from set
print(s)

print("==================================")

#empty set
s1  = ()
s2 = set()
print(type(s1),type(s2))
#<class 'tuple'> <class 'set'>

print("==================================")

s1 = {1,2,3,4}
s2 = {3,4,5,6}
s3 = {3,7,8}
print(s1.union(s2,s3))
print(s1.intersection(s2,s3))
print(s1.difference(s2,s3))
print(s1.symmetric_difference(s2))

print("==================================")

s1 = {1,2,3,4}
s2 = {3,4,5,6}
s3 = {3,7,8}
print(s1|s2|s3)#union
print(s1&s2&s3)#intersection
print(s1-s2-s3)#difference
print(s1^s2)#symmetric_difference
print(s1)

print("==================================")

#set operations with update
s1 = {1,2,3,4}
s2 = {3,4,5,6}
s3 = {3,7,8}
s1.intersection_update(s2,s3)
print(s1,s2,s3)
s1.difference_update(s2)
print(s1)
s1.symmetric_difference_update(s2)
print(s1)

print("==================================")

#subset,superset and disjoint
s1={1,2,3}
print(s1.issubset({1,2,3,4,5}))
print(s1.issubset({1,2,3,4,5}))
print(s1.issuperset({1,2,3,4,5,}))
print(s1.isdisjoint({4,5}))
