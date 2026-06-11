#1
email={'ram':'ram@example.com',
       'shyam':'shyam123@example.com'}
name=input('enter a username')
print(email.get(name,'user not found'))

email={'ram':'ram@example.com',
       'shyam':'shyam123@example.com'}
name=input('enter a username')
if name in email:
    print(email[name])
else:
    print(email.get(name,'user not found'))

#2
shopping_list={'milk','eggs','bread'}
bought={'bread','eggs'}
unbought_items=shopping_list.difference(bought)
print(unbought_items)
if not unbought_items:
    print('shopping_complete')
else:
    print(f'unbought items: {unbought_items}')    

#4
votes = ['blue','red','blue','green','red','blue']
blue_count = votes.count('blue')
if blue_count >= 3:
    print('blue wins')
else:
    print('blue loses')

