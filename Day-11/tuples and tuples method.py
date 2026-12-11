#Tuple characteristics
# ordered collection

t = (1,2,'hi','hello',9.0,1,2)
print(t)

print("========================")

#indexing and slicing
t = (1,2,'hi','hello',9.0,1,2)
print(t[-2])
print(t[3])
print(t[:-4:-1])
print(t[-5:-2:-1])

print("========================")

t = (1,2,3,[10,20,30],4,5)
print(t[3])
t[3].append(40)
print(t)

print("========================")

# empty tuple representation
t1 = ()
t2 = tuple()
print(type(t1),type(t2))

print("========================")

# single elements representation in list and tuple
l1 = [0]
t1 = (0)
t2 = (0, )
print(type(l1),type(t1),type(t2))

print("========================")

#Tuple packing and tuple unpacking
student = "Lahareesh",20,98.0
print(student)
#tuple unpacking
name,age,percentage = student
print(name)
print(age)
print(percentage)

print("========================")

#Tuple Operations
#1.Tuple Concatination
t1 = (1,2,3)
t2 = (4,5)
print(t1 + t2)
#2.Tuple Repetation
print(t1 * 3)
print((0) * 10)

print("========================")

#Tuple Methods:
#1.index
t1 = (1,2,2,3,4,5,6)
print(t1.index(2))
print(t1.count(2))
print(t1.count(5))
