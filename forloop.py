# number=[1,2,3,4,7,9,11]
# for i in number:
#     if i % 2!=0:
#         print(i)

# number=[1,2,3,4,7,9,11]
# odd = []
# even = []
# for i in number:
#     if i % 2!=0:
#         odd.append(i)
#     else:
#         even.append(i)
# print(even)
# print(odd)


# items = ['apple','orange','garpes']
# for i in items:
#     if len(i)>5:
#         print(i)


# items = ['apple','orange','garpes']
# for i in items:
#     if i.startswith('a') or i.startswith("g"):
#         print(i)


# sample = [1,2,3,4,'apple','orange',2+3j,11.2,45.3]
# string = []
# integer = []
# complex = []
# decimal = []
# for i in sample:
#     if isinstance(i,int):
#         integer.append(i)
      

# cart = {'apple': (2,10),'orange': (3,145),'banana': (4,335)}   
# total=0   
# for key,value in cart.items():
#     print(f'{key} {value[0] * value[1]}')
#     total+value[0]*value[1]
# print(f'your final amount is: {total}')    

cart = {'apple': (2,10),'orange': (3,145),'banana': (4,335)}   
total=0   
for key,(quantity,price) in cart.items():
    total_price = quantity * price
    print(f'{key} {total_price}')
    total+=total_price
print(f'your final amount is: {total}')





