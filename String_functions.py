# Sample print statement
print("Hello World") 

# Printing statement assigned to the variable
message = 'Hello World'
print(message)

message1 = 'Ashiq\'s World'
print(message1)

#Using len() function
print(len(message))
print(len(message1))

#String indexing
print(message[0])
print(message1[12]) #string index out of range error

#String slicing
print(message[0:5])
print(message[6:])
print(message[:10])

#Common string methods
print(message.upper())
print(message.lower())
print(message.count('Hello'))
print(message.count('l'))
print(message.find('World'))
print(message.find('Universe'))
print(message.replace('World', 'Universe'))


greeting = "Hello"
name = "Ashiq"
message = greeting + ', ' + name + ' Welcome!'
print(message)
message = '{}, {}. Welcome!'.format(greeting,name)
print(message)
message = f'{greeting}, {name}. Welcome!'
print(message)

num = [1,2,3,4,5]
# print(dir(name))
print(dir(name))
# print(help(str))

text = "hello"
text_1 = ""
change = text.zfill(3)
print(change)
change = text_1.zfill(5)
print(change)