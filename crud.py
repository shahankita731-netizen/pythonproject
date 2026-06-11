#1
# user = ['Ram','Hari']
# print('1. add user')
# print('2. remove user')
# print('3. modify user')
# print('4. delete user')
# print('5. exit')
# for i in range(4):
#     user_input = int(input('press the number (1 to 5): '))
#     if user_input == 1:
#      user.append('shyam')
#      print(user)
#     elif user_input == 2:
#         for i,j in enumerate(user):
#          print(i,'',j)
#     elif user_input == 3:
#         index_number= int(input('enter the index number to modify user '))
#         if index_number > 0 and index_number < len(user):
#             user[index_number]='gita'
#             print(user)
#         else:('invalid index number')
#     elif user_input == 4:
#         index_number= int(input('enter the index number to modify user '))
#         if index_number > 0 and index_number < len(user):
#          user.pop(0)
#         else:('invalid index number')
#     elif user_input == 5:
#         break



#4
# list1 = ['Black','Red','Maroon','Yellow']
# list2 = ['#000000','#ff0000','#800000','#ffff00']
# color_dict = [dict(zip(list1, list2))]
# print(color_dict)


# color_names = ['Black', 'Red']
# color_codes = ['#000000', '#ff0000']
# new_items=[]
# for i in zip(color_names, color_codes):
#     new_items.append({i[0]: i[1]})
# print(new_items)









library = []
print('1. Add book')
print('2. view all books')
print('3. update book')
print('4. remove book')
print('5. search book')
print('6. exit')
for i in range (4):
    num = int(input('press a number (1 to 6): '))
    if num ==1:
        title = input('enter title of the book')
        author = input('enter authors name')
        library.append({'title':title, 'author':author})
        print('new book added successfully')
    elif num==2:
        if len(library) == 0:
            print('Book not found')
        else:
            for i, j in enumerate(library):
                print(i, 'Title:', j['title'], '| Author:', j['author'])
    elif num == 3:
        index_num = int(input('enter index number to update book'))
        if index_num >= 0 or index_num < len(library):
            new_title = input('enter new title')
            new_author = input('enter new author')
            library[index_num]['title'] = new_title
            library[index_num]['author'] = new_author
            print('book updated successfully')
        else:
            print('invalid index number')
    elif num ==4:
        remove = int(input('enter index number to remove a book'))
        if index_num >= 0 or index_num < len(library):
            library.pop(index_num)
            print('book removed successfully')
        else:
            print('invalid index number')
    elif num ==5:
        if len(library)== 0:
            print('book not available')
        else:
            search = input('enter book title to search' ).lower()
            found =False
            for i, j in enumerate(library):
                if j['title'].lower() == search:
                    print(i, 'Title:', j['title'], '| Author:', j['author'])
                    found = True
            if found == False :
                print('book not found')
    elif num == 6:
        print('exitted')
        break
else:
    print('invalid choice')










contact_details = [
    {'name': 'ram', 'phone': '9899999999', 'email': 'ram123@email.com'},
    {'name': 'sita', 'phone': '1122334455', 'email': 'sita324@email.com'}
]

print('1. Add Contact')
print('2. View All Contacts')
print('3. Update Contact')
print('4. Delete Contact')
print('5. Search Contact')
print('6. Exit')

while True:
    user_input = int(input('Press the number (1 to 6): '))

    if user_input == 1:
        name = input('Enter name: ')
        phone = input('Enter phone number: ')
        email = input('Enter email: ')

        if len(phone) == 10 and phone.isdigit():
            if '@' in email:
                contact_details.append({
                    'name': name,
                    'phone': phone,
                    'email': email
                })
                print('Contact added successfully')
            else:
                print('Invalid email format')
        else:
            print('Phone number must be 10 digits')

    elif user_input == 2:
        if len(contact_details) == 0:
            print('No contacts found')
        else:
            for i, j in enumerate(contact_details):
                print(i, 'Name:', j['name'],
                      'Phone:', j['phone'],
                      'Email:', j['email'])

    elif user_input == 3:
        index_number = int(input('Enter index number to update contact: '))

        if index_number >= 0 and index_number < len(contact_details):

            name = input('Enter new name: ')
            phone = input('Enter new phone number: ')
            email = input('Enter new email: ')

            if len(phone) == 10 and phone.isdigit():
                if '@' in email:
                    contact_details[index_number]['name'] = name
                    contact_details[index_number]['phone'] = phone
                    contact_details[index_number]['email'] = email

                    print('Contact updated successfully')
                else:
                    print('Invalid email format')
            else:
                print('Phone number must be 10 digits')
        else:
            print('Invalid index number')

    elif user_input == 4:
        index_number = int(input('Enter index number to delete contact: '))

        if index_number >= 0 and index_number < len(contact_details):
            contact_details.pop(index_number)
            print('Contact deleted successfully')
        else:
            print('Invalid index number')

    elif user_input == 5:
        search_name = input('Enter name to search: ').lower()
        found = False

        for i, j in enumerate(contact_details):
            if j['name'].lower() == search_name:
                print(i, 'Name:', j['name'],
                      'Phone:', j['phone'],
                      'Email:', j['email'])
                found = True

        if found == False:
            print('Contact not found')

    elif user_input == 6:
        print('Program exited')
        break

    else:
        print('Invalid choice')








contact_details = [
    {'name': 'ram', 'phone': '9899999999', 'email': 'ram123@email.com'},
    {'name': 'sita', 'phone': '1122334455', 'email': 'sita324@email.com'}
]
print('1. add contact')
print('2. view contact')
print('3. update contact')
print('4. delete contact')
print('5. search contact')
print('6. exit')
for i in range(5):
    num = int(input('press a number (1 to 6): '))
    if num == 1:
        name = ('enter name: ')
        phone = ('enter phone number: ')
        email = ('enter email: ')
        if len(phone)== 10 and phone.isdigit():
            if '@' in email:
                contact_details.append({'name':name,
                                        'phone':phone,
                                        'email':email
                                        })
                print('contact added successfully')
            else:
                print('invalid email')
        else:
            print('invalid phone number')
    elif num ==2 :
        if len(contact_details)==0:
            print('no contacts found')
        else:
            for i, j in enumerate(contact_details):
                print(i, 'Name:', j['name'],
                      'Phone:', j['phone'],
                      'Email:', j['email'])
    elif num == 3:
        index_num =int(input('enter index number to update contacts'))
        if index_num >= 0 and index_num < len(contact_details):
             name = input('enter new name: ')
             phone = input('enter new phone number: ')
             email = input('enter new email: ')
             if len(phone) == 10 and phone.isdigit:
                 if '@' in email:
                     contact_details[index_num]['name'] = name
                     contact_details[index_num]['phone'] = phone
                     contact_details[index_num]['email'] = email
                     print('contact added successfully')
                 else:
                     print('invalid email')
             else: 
                 print('invalid phone number')
        else:
            ('print invalid index number')
    elif num == 4:
        index_num = int(input('enter index number '))
        if index_num >= 0 and index_num < len(contact_details):
            contact_details.pop(index_num)
        else:
            print('invalid index number')
    elif num == 5:
        search_name = input('Enter name to search: ').lower()
        found = False

        for i, j in enumerate(contact_details):
            if j['name'].lower() == search_name:
                print(i, 'Name:', j['name'],
                      'Phone:', j['phone'],
                      'Email:', j['email'])
                found = True

        if found == False:
            print('Contact not found')
    elif num == 6:
        print('Program exited')
        break

    else:
        print('Invalid choice')








contact_details = [
    {'name': 'ram', 'phone': '9899999999', 'email': 'ram123@email.com'},
    {'name': 'sita', 'phone': '1122334455', 'email': 'sita324@email.com'}
]
choice = 0
while choice != 6:
    print('1. Add Contact')
    print('2. View All Contacts')
    print('3. Update Contact')
    print('4. Delete Contact')
    print('5. Search Contact')
    print('6. Exit')
    choice = int(input('Press the number (1 to 6): '))
    if choice == 1:
        contact_details.append({
            'name': 'hari',
            'phone': '9876543210',
            'email': 'hari@email.com'
        })
        print('Contact added successfully')
        print(contact_details)
    elif choice == 2:
        for i, j in enumerate(contact_details):
            print(i, j)
    elif choice == 3:
        index_number = int(input('Enter index number to update: '))
        if index_number >= 0 and index_number < len(contact_details):
            contact_details[index_number]['name'] = 'gita'
            contact_details[index_number]['phone'] = '9999999999'
            contact_details[index_number]['email'] = 'gita@email.com'
            print('Contact updated successfully')
            print(contact_details)
        else:
            print('Invalid index number')
    elif choice == 4:
        index_number = int(input('Enter index number to delete: '))
        if index_number >= 0 and index_number < len(contact_details):
            contact_details.pop(index_number)
            print('Contact deleted successfully')
            print(contact_details)
        else:
            print('Invalid index number')

    elif choice == 5:
        search_name = 'ram'
        found = False

        for i, j in enumerate(contact_details):
            if j['name'].lower() == search_name.lower():
                print(i, j)
                found = True

        if found == False:
            print('Contact not found')

    elif choice == 6:
        print('Program exited')

    else:
        print('Invalid choice')










