cart=['apple','orange','grapes']
cart.append([10,20])
cart.extend([10,20])
cart.insert(0,'milk')
print(cart)


cart=['apple','orange','grapes']
cart.remove('apple')
cart.pop()
print(cart)

cart=['apple','orange','grapes']
removed_item = cart.pop()
print(cart)

#all the items in the list will be removed
cart=['apple','orange','grapes']
cart.clear()
print(cart)

#modify list
cart=['apple','orange','grapes']
cart[0]='milk'
print(cart)


#tuple
cart = ('apple','orange','garpes')
cart = list(cart)
cart[0] = 'milk'
cart = tuple(cart)
print(cart)




