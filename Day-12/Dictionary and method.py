#Dictionary characteristics
#1.ordered collection
details = {'name':'Lahareesh','age':20,'course':'python'}
print(details)

print("=================================================")

#Dictionary key are unique:
details = {'name':'lahareesh','course':'python','age':20,'course':'java'}
print(details)

print("=================================================")

#mutable data type can't be used as keys
#details = {'name':'lahareesh','course':'python',[1,2,3]:20,'course':'java'}
#print(details)TypeError: cannot use 'list' as a dict key (unhashable type: 'list')


print("=================================================")

#Access dictionary value through the key
details = {'name':'lahareesh','course':'python','age':20,'course':'python','course':'java'}
print(details['name'])
print(details['course'])
#print(details['location'])KeyError: 'location'


print("=================================================")

#mutable
#update dictionary values,and item assignment
#While updating the dictionary values,if key is already exists,value will update,otherwise it will add new item to dictionary
details = {'name':'lahareesh','course':'python','age':20,'course':'python','course':'java'}
details['name'] = '$Lahareesh'
print(details)
details['course'] = 'SQL'
print(details)
#item assignment
details['Location']='India'
details['age'] +=1
print(details)

print("=================================================")

details = {'name':'shiva','course':'python','age':20,'course':'python'}
print(details.get('name'))
print(details.get('course','java'))
print(details.get('location'))
print(details.get('location','india'))
