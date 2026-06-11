pw = input('Enter you secret password:')
pw = pw.lower()
pw = pw.replace('a','@').replace('e','3').replace('i','!').replace('o','0').replace('s','$')
pw = pw+'0##9'
print('your secrect password is',pw)


