student_records={}
student_records['ram']=98
student_records.update({'ram':99,'shyam':99})
print(student_records)


student_records={'ram':99,'shyam':88}
del student_records['ram']
print(student_records)

student_records={'ram':99,'shyam':88}
student_records.pop('shyam')
student_records.popitem()
print(student_records)

student_records={'ram':99,'shyam':88}
# student_records.pop('shyam')
removed_items=student_records.popitem()
print(removed_items)


student_records={'ram':99,'shyam':88}
for i in student_records:
    print(i)

for i in student_records.items():
    print('i' 'j')

for i in student_records.keys():
    print(i)

for i in student_records.items():
    print(i)


student_records={'ram':99,'shyam':88}
s_records=student_records.get('hari','users not found')
print(s_records)


student_records={'ram':{'math':99,'science':88},
                    'shyam':{'math':88,'science':77}}
print(student_records['ram']['math'])

students_records={'ram':{'math':[99,98,77],'science':88},
                    'shyam':{'math':88,'science':77}}
print(students_records['ram']['math'][1])