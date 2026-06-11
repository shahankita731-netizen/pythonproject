name='ram is a boy'
corrected_data=name.replace('rd' , 'RM').replace('m' , 'M')
print(corrected_data)

name='ram is a boy'
corrected_data=name.maketrans('rd' , 'RM')
print(name.translate(corrected_data))





timestamp='2026,11,12'
print(timestamp.split(','))

employee_records='ram bahadur, 13, 200000'
print(employee_records.split('m'))
 

first_name='ram'
middle_name='bahadur'
last_name='kc'
print(first_name,middle_name,last_name,sep='_')


first_name='ram'
middle_name='bahadur'
last_name='kc'
print(first_name+'_'+middle_name+'_'+last_name)

first_name='ram'
middle_name='bahadur'
last_name='kc'
print('_'.join((first_name,middle_name,lastname)))

first_name='ram'
middle_name='bahadur'
last_name='kc'
print('_'.join(items))



