##Case Conversion Method:
print("========================")
word = "  python programming is very interesting and python is easy to learn  "
print(word)
print(word.upper())
print(word.lower())
print(word.title())
print(word.swapcase())
print(word.capitalize())

print("========================")

##White space removing method
print("=======================")
word = "                  Python                           "
print(word)
print(word.strip())
print(word.lstrip())
print(word.rstrip())

print("========================")

print("=======================")
word = "@@@@@@@@@@@@@@@@@@@@@Python@@@@@@@@@@@@@@@@@@@@"
print(word)
print(word.strip('@'))
print(word.lstrip('@'))
print(word.rstrip('@'))

print("========================")

##Sub-string index find
word = "  python programming is very interesting and python is easy to learn  "
print(word.index('e'))
print(word.index('is'))
#print(word.index('z'))#ValueError: substring not found

word = "  python programming is very interesting and python is easy to learn  "
print(word.find('e'))
print(word.find('is'))
print(word.find('z'))#-1

print("========================")

word = "python programming is very interesting and python is easy to learn"
print(word.find('p',6))#it will be check after 6 position 
print(word.find('is',18))
print(word.find('z'))#-1

print("========================")

#find the sub string count
word = "python programming is very interesting and python is easy to learn"
print(word.count('p'))
print(word.count('z'))
print(word.lower().replace('very','Fun'))
print(word.replace('very','good'))

print("===========================")

#spliting string into substrings:
print("=========================")
word = "python programming is very interesting and python is easy to learn"
print(word.split())
print(word.split('is'))
print(word.split('easy'))
print(word.split('z'))

print("===========================")


#join(list_of_words)
print("=========================")
word = "python programming is very interesting and python is easy to learn"
print("".join(word))
print(" ".join(word))
print("-".join(word))
print("\n".join(word))

print("===========================")

word = "python programming is very interesting and python is easy to learn"
print(word.strip())
print(word.count('python'))
print(word.find('interesting'))
print(word.replace('easy','powerful'))
print(word.split())
