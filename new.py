password = input('enter a password')
password = password.lower()
print(password.comprasion())


fullname='rahUL dahaL'
print(fullname.title())

password = input('enter password:')
password = password.lower()
print('password is:',password)

name='spiderman no way home'
print(name.title())

heading = 'annual sports day'
heading = heading.upper()
print(heading)

word = 'hELLO wORLD'
word = word.swapcase()
print(word)


hashtags = "Python, Coding, Nepal, Tech"
hashtags = " ".join("#" + tag.strip() for tag in hashtags.split(","))
print(hashtags)


name = "Ram, Shyam, Hari, Sita"
passengers = name.split(",")
count = len(passengers)
print("Total passengers=", count)

word = ['The', 'flight', 'departs', 'at', '6AM']
word = " ".join(word)
print(word)



age = input('Enter age: ')
if age.isdigit():
   print('Valid age')
else:
   print('Invalid age')
 
username = input('Enter username: ')
if username.isalnum():
   print('Valid username')
else:
   print('Invalid username')


name = input('Enter name: ')
if name.isalpha():
   print('Valid name')
else:
   print('Invalid name')

pin = input('Enter PIN: ')
if pin.isupper():
   print('Valid PIN')
else:
   print('Invalid PIN')
 

form = input('Enter something: ')
if form.isspace():
   print('Only spaces entered')
else:
   print('Valid input')