name = "pranav"

nameshort = name[0:3] #start from index 0 and go up to index 3 (not including 3)
print(nameshort) #prints pra
character = name [0] #accessing the first character of the string

print(character) #prints p
character = name [0:6] #start from index -1 and go up to index -6 (not including -6)
print(character) 

print (len(name)) #prints the length of the string

a="0123456789"
print(a[0:10:2]) #prints 02468
B="ABCDEFGHIJKLMNOPQRSTUVWXZ"
print (len(B)) #prints 26
print(B[0:26:2]) #prints ACEGIKMOQSUWY

# IF THERE IS A NEGATIVE INDEX, IT STARTS FROM THE END OF THE STRING
# IF I WRITE NOTHING IN THE STARTING INDEX, IT STARTS FROM THE BEGINNING OF THE STRING 
# I.E. INDEX 0
# IF I WRITE NOTHING IN THE ENDING INDEX, IT GOES UP TO THE END OF THE STRING. 
# IN THIS CASE INDEX 25.
# BECAUSE THE STRING IS OF LENGTH 26, THE LAST INDEX IS 25.KYUKI HUM 0 SE COUNT KARTE HAIN, 
# ISLIYE LAST INDEX 25 HAI.
