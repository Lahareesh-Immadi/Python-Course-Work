pan = input().upper()
if len(pan) == 10:
    if pan[:5].isalpha() and pan[5:9].isdigit and pan[-1].isupper:
        print("valid pan number")
    else:
      print("Invalid pan number")
else:
      print("Invalid pan number")

print("===========================")

#List
l = [1,2,3,1,2,'Hello',10.25]
print(l)

#access list element by index:
l = [1,2,3,1,2,'Hello',10.25]
print(l[1])
print(l[5])

print("============================")

#slicing:
l = [1,2,3,1,2,'Hello',10.25]
print(l[-6:3])
print(l[4:-1:-1])
print(l[10: :-1])
print(l[-100:])
print(l[::2])

print("============================")

#List operations
#1.list Concatination
l1 = [1,2,3,4]
l2 = [4,5,6]
print(l1+l2)

print("============================")
#2.list repetation
l1 = [1,2,3]
print(l1 * 3)
print([0] * 10)
print(l1 * 10)
