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

uppercase_my_str = my_str.upper() # HELLO WORLD
lowercase_my_str = my_str.lower() # hello world

str = "  aa  "
stripped = str.strip() # aa

replaced_my_str = my_str.replace('Hello', 'Hi')
split_words = my_str.split() # ["Hello", "World"]

my_list = ['hello', 'world']
joined_my_str = ' '.join(my_list) # hello world

starts_with_hello = my_str.startswith('Hello') #True
ends_with_world = my_str.endswith('world') # True

world_index = my_str.find('world') # Returns the index of the first occurrence of substring, or -1 if it doesn't find one.
o_count = my_str.count('o')

my_str = 'hello world'
title_case_my_str = my_str.title() #Returns a new string with the first letter of each word capitalized.

msg = "It's a sunny day"
quote = 'She said, "Hello World!"'
#Escape characters
msg = 'It\'s a sunny day'
quote = "She said, \"Hello!\""