name = "pranav"
print(len(name))
print(name.endswith("nava"))

print ("name")
print (name.endswith ("pra"))
print (name.capitalize())
# by default, the capitalize() method converts the first character of a string to uppercase and the rest to lowercase.

a="shandilya"
print(name+a.capitalize())
#this will print pranavShandilya because the first character of the string "shandilya" is converted to uppercase and the rest to lowercase.
#if i want to erite PranavShandilya,i will have to write name.capatilize()+a.capitalize().
print(name.capitalize()+a.capitalize())
# it gives me the output PranavShandilya,
# because both the first characters of the strings "pranav" and "shandilya" are converted to uppercase and the rest to lowercase.
P=("pranav is a good coder")

print(P.replace("good","excellent"))
# here, the replace() method is used to replace the substring "good" with "excellent" in the string P. 
# The output will be "pranav is a excellent coder".
