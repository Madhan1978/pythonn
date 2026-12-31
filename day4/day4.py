'''
a = 2 + 4.5 + True + 35 + 2 + 5j
print(a)   #44.5 + 5j
'''
#int,float,bool,complex can perform arithemetic operations

#BODMAS   --- >  brackets,divisions,multiplication,addition,subtraction


#Sequence Types --> Lists,Strings,Tuples,Sets,FrozenSets,Mapping (Dict)

#Sequence is a collection of objects (same/different)

#Lists --> A List is a Mutable,Ordered,Indexed,Heterogenous Sequence type (we will enclose it in aa square brackets,we sep by commas)

"""
subjects = ['pyt',1.5,'mysql',1.5,'aptitude']
'''
print(subjects)
print(type(subjects))
print(len(subjects)) #len() which returns no.of items in a collection
print(subjects[1])  #indexing starts at 0 and ends at len(obj)-1
#Mutable --> we can modify the elements in collection
subjects[1] = 2.5
print(subjects)
'''

#typecasting for above lists --> int,float,complex,bool
'''
a = str(subjects) # whole thing convert into string(every char is mapp into index
print(a)
'''

subjects[1] = int(subjects[1])
print(subjects)

#print(len(a))

#print(a[0])

d = bool(subjects)
print(d) # --> True
e = bool([])
print(e) # --> False
"""



#Strings --> Sequence of Unicode characters ,where we use single,double
#Srings are Indexed,Oredered,Immutable sequence
"""
id = '00123' # str to int only nums possible
print(id)
'''
id = int(id)
print(type(id))
'''
'''
id = float(id)
print(type(id))
'''

print(list(id))

print(bool(id))
"""



#Tuple --> It is Indexed,Ordered,Immutable sequence,we use parenthesis(())
#to denote the data..(coordinates,directions)
'''
data = (1,1.5,'code')

print(bool(data))

print(str(data))

print(list(data))
'''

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
