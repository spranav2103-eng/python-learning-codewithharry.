a=22
t= type(a) #class 'int'
print (t)

# but if a is decimal number then the type of a will be float.
# for example:
a= 22.5
t= type(a) #class 'float'
print (t)

# now if i type a name in quotes then the type of a will be string.
# for example:
x= "hello"
t= type(x) #class 'str'
print (t)
#  it dosent matter whatever is inside the quotes it will be string. for example:
x= "22.5"
t= type(x) #class 'str'

print (t)

# but if i write something in quotes and then convert it to int or float then the type of a will be int or float. for example:
x= "22"
a= int(x)
t= type(a) #class 'int'
print (t)

x= "22.5"
a= float(x)
t= type(a) #class 'float'
print (t)