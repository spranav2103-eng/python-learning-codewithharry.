print("Welcome to the Simple Caesar Cipher Program!")

encrypt_decrypt = input("Do you want to encrypt or decrypt? (encrypt/decrypt): ")
if encrypt_decrypt == "encrypt":
    text = input("Enter the text to encrypt: ")
    shift = int(input("Enter the shift value (1-25): "))
    encrypted_text = ""
    
    for char in text:
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')
            encrypted_char = chr((ord(char) - shift_base + shift) % 26 + shift_base)
            encrypted_text += encrypted_char
        else:
            encrypted_text += char
            
    print("Encrypted text:", encrypted_text)    
elif encrypt_decrypt == "decrypt":
    text = input("Enter the text to decrypt: ")
    shift = int(input("Enter the shift value (1-25): "))
    decrypted_text = ""
    
    for char in text:
        if char.isalpha():
            shift_base = ord('A') if char.isupper() else ord('a')
            decrypted_char = chr((ord(char) - shift_base - shift) % 26 + shift_base)
            decrypted_text += decrypted_char
        else:
            decrypted_text += char
            
    print("Decrypted text:", decrypted_text)

user_choice = input("Do you want to perform another operation? (yes/no): ")
if user_choice.lower() == "yes":
    # Restart the program
    exec(open(__file__).read())
else:
    print("Thank you for using the Simple Caesar Cipher Program!")
    