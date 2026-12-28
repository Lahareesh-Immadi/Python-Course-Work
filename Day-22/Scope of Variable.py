x = 10
def outer(a):
    y = a + x
    def inner(b):
        z = b + x + y
        return z
    y = y + inner(a)
    return y
res = outer(x)
print(res)

print("============================")


x = 10
def outer(a):
    x = 20
    y = a + x
    return y
res = outer(x)
print(res)
print(x)

print("============================")

x = 10
def outer(a):
    y = a + x
    return y
res = outer(x)
print(res)

print("============================")

x = 10
def outer(a):
    x = a
    x = a + 1
    return x
res = outer(x)
print(res)
