heading = "palindrome checker"
print(heading.center(50, "-"))

while True:
    word = input("Enter the word to check if it is a palindrome ""or type exit to exit: ").strip().lower()

    if word == "exit":
        print("Exiting the program.")
        break

    if word == word[::-1]:
         print(word + " is a palindrome")
    else:
        print(word + " is not a palindrome")

