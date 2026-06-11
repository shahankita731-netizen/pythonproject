# item  = ['milk', 'bread', 'eggs']
# count = {}
# for i in item:
#     if i in count:
#         count[i] += 1
#     else:
#         count[i] = 1
# print(count)

# items = ['milk', 'apple', 'apple']
# cart = {}
# for i in items:
#     if i in cart:
#         cart[i] = cart[i] + 1
#     else:
#         cart[i] = 1
# print(cart)


# number = [2,3,4,5,6,7]
# for i in number:
#     for j in range(1,11):
#         print(f'{i} x {j} = {i*j}')
#     print()

# for i in range(24):
#     for j in range(60):
#         for k in range(60):
#             print(i, j, k)


# for r in range(6):
#     for c in range(5):
#         if c==0 and r!=0:
#             print('*', end=' ')
#         elif c==1 and (r==0 or r==4):
#             print('*', end=' ')
#         else:
#             print(' ', end=' ')
#     print()    



# for r in range(5):
#     for c in range(7):
#         if (c==5 or c==6) and r!=0:
#             print('*', end=' ')
            

# for r in range(6):
#     for c in range(5):
#         if (c == 0 or c==4) and r!=0:
#          print('*', end=' ')
#         elif (c==1 or c==2 or c==3) and (r ==0 or r==4):
#             print('*', end=' ')
#         else:
#             print(end='  ')
#     print()

    
for r in range(6):

    # A
    for c in range(5):
        if ((c == 0 or c == 4) and r != 0) or \
           ((c == 1 or c == 2 or c == 3) and (r == 0 or r == 3)):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print('  ', end='')

    # N
    for c in range(5):
        if c == 0 or c == 4 or r == c:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print('  ', end='')

    # K
    for c in range(5):
        if c == 0 or (r + c == 4) or (r - c == 1):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print('  ', end='')

    # I
    for c in range(5):
        if r == 0 or r == 5 or c == 2:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print('  ', end='')

    # T
    for c in range(5):
        if r == 0 or c == 2:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print('  ', end='')

    # A
    for c in range(5):
        if ((c == 0 or c == 4) and r != 0) or \
           ((c == 1 or c == 2 or c == 3) and (r == 0 or r == 3)):
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()









