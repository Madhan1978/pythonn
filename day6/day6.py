#Assignment Operataors --> These opeartors help us to assign , update the values(#=,+=,-=,*=,/=,%=,//=,**=)
'''
name,sub='saketh','pyt'
print(name+ ' ' +sub)

b = name<sub
print(b);

print('new' > 'pyt')
print(ord('A'))  # ASCII values for cap letters --> 65-90
print(ord('a'))  # ASCII values for lower case letters --> 97-122
'''


#Logicl Opertors -->  They rely on multiple conditions --> and,or,not
#and --> needs all conditions to be satisfied
#or --> ay one one condition should satisfy



#Membership Operators --> check for the existance in a collection(in,not in
'''
std = "suneel"
batch = ['madhan','suneel','shree','sudheer']
print(std in batch)
print(24 in [1,3,24])
print(24 in range(25))
print('mad' in {'mad':'thop'}) #dictionary only indexed keys
'''


#Input formatting --> accept input from user --> input()

print("is suneel is lgbtq??")
d = input()
if d == "yes":
    print("suneel likes men");
elif d == "no":
    print("suneel will do great job");
else:
    print("pedo na das");



