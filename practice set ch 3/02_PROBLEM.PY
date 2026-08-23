letter = '''
Dear <|Name|>,
You are selected!
<|Date|>'''

A = input("ENTER YOUR NAME:")

# use a valid variable name for the date
date_str = input("ENTER DATE (DD/MM/YYYY): ")

print(letter.replace("<|Name|>", A).replace("<|Date|>", date_str))
