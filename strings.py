my_str_1 = 'Hello'
my_str_2 = "World"

str_plus_str = my_str_1 + ' ' + my_str_2
print(str_plus_str) # Hello World

name = 'John Doe'
age = 26

name_and_age = name + age
print(name_and_age) # TypeError: can only concatenate str (not "int") to str

name_and_age = name + str(age)
print(name_and_age) # John Doe26

#F-strings start with f (either lowercase or uppercase) before the quotes, and allow you to embed variables or expressions
# inside replacement fields indicated by curly braces ({})
name_and_age = f'My name is {name} and I am {age} years old'

print(len(name_and_age)) # to find length
my_str = 'Hello world'
print(my_str[-1])  # d negative index allows to access last character
print(my_str[-2]) # l
print(my_str[1:4]) #ell
print(my_str[:7])  # Hello w
print(my_str[8:])  # rld
print(my_str[:])  # Hello world
print(my_str[0:11:2])  # Hlowrd string[start:stop:step]
print(my_str[::-1]) # dlrow olleH , reverse
print('Hello' in my_str)  # True
print('hi' in my_str)    # False

msg = "It's a sunny day"
quote = 'She said, "Hello World!"'
#Escape characters
msg = 'It\'s a sunny day'
quote = "She said, \"Hello!\""