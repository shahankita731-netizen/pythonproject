cart={*()}
cart.add(10)
cart.update({10,20})
print(cart)


cart={'apple','orange','garpes'}
cart.remove('apple')
cart.discard('apple')
cart.pop()
print(cart)

cart={'apple',1,2,3,2+37,'orange',True,'garpes'}
print(cart)
cart.pop()
print(cart)

customer={'ram','shyam','hari'}
customer_order={'sita','ram'}
#cart1=cart1.union(cart2)
#cart1=cart1.intersection(cart2)
#cart=cart1.isdisjoint(cart2)
#cart=cart1.issubset(cart2)
# # cart=cart1.issubset(cart2)
#cart=cart.issuperset(cart2)

#cart=cart1.symmetric_difference(cart2)
#cart=customer.difference(customer_order)
print(cart) 