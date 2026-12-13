#key()
details = {'name':'Lahareesh','course':'python','age':22}
print(details.keys())
#values
print(details.values())
#Items()
print(details.items())

print("=================================================")

#in dictionary reference can be shared
details = {'name':'Lahareesh','course':'python','age':22}
print(details)
keys=details.keys()
values=details.values()
items=details.items()
details['location']='india'
print(keys)
print(values)
print(items)
print(details)

print("=================================================")

#item adding method
#update(new_dict):The old_dictionary item updates with new dictionary item
details = {'name':'Lahareesh','course':'python','age':22}
details.update({'location':'india','course':'DSA'})
print(details)

print("=================================================")

#item removing method
#1.pop(key)
details =  {'name':'Lahareesh','course':'python','age':22}
print(details)
print(details.pop('name'))
print(details)

print("=================================================")

#2.popitem()
details = {'name':'Lahareesh','age':22,'course':'python'}
print(details.popitem())
print(details)

print("=================================================")
#clear()
details = {'name':'Lahareesh','age':22,'course':'pyhton'}
print(details)
print(details.clear())
print(details)

