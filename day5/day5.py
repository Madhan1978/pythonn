#Sets
'''
data = set()
data = {1,3,4}
print(data)
#d = str(data)
#print(type(d))
f = list(data)
print(type(f))

t = tuple(data)
print(type(t))

e = str(complex(float(bool(set()))))
print(e)
'''

#frozenSets are immutable,unindexed,unoredered,unique values
g = frozenset((1,2,4,5,7))
print(g)
print(type(g))


#Mapping objects (Dictionaries) --> Oredered,Mutable collection,we have ket-value pairs

user = {'id':'001',
        'name':['max','mad'],
        'batch':'da',
        'place':'heavenly grounds'}
print(len(user))
print(user)
print(user['name'])

z = set((user))
print(type(z))
