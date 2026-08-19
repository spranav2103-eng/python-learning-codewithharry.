#escape sequence characters are special characters that are used to represent certain actions or formatting in strings.

#they are represented as a \ for example, \n is used to represent a new line,
#\t is used to represent a tab space, 
#and \\ is used to represent a backslash character.
# for example 


# a="pranav is a good coder
# but not a master of coding"


# print(a)
# this will give me an error because the string is not closed properly.
# now if i use \ 

a="pranav is a good coder\nbut not a master of coding"
print(a)

# the line will be printed in two lines because of the \n escape sequence character.
# video at 1:38:50
b="pranav is a good coder,\tbut not a master of coding"

print(b)

c="pranav is a good coder\\but not master of coding"

print(c)

d="pranav is a good coder\bbut not master of \"coding\""

print(d)
