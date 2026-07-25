# exercise 01) Validate an email format.
email = input("Enter your email: ")

if " " in email:
    print("Invalid email")

elif email.count("@") != 1:
    print("Invalid email")

else:
    at = email.index("@")

    username = email[:at]
    rest = email[at + 1:]

    if len(username) == 0:
        print("Invalid email")

    elif "." not in rest:
        print("Invalid email")

    else:
        dot = email.rindex(".")      # Last dot

        domain = email[at + 1:dot]
        extension = email[dot + 1:]

        if len(domain) == 0:
            print("Invalid email")

        elif len(extension) == 0:
            print("Invalid email")

        elif not username.replace(".", "").replace("_", "").isalnum():
            #to check other than ".", "_",numbers and letter,
            # when remove . and _ after can check with isalnum
            # to check only letter and numbers
            print("Invalid email")

        else:
            print("Valid email")


# exercise 02) Validate a phone number.


Phone_number=input("Enter your phone number :")
Phone_number1 = Phone_number.replace(" ", "")

if Phone_number1.isdigit():
    if len(Phone_number1)<=15 and len(Phone_number1)>=7:
        print("Phone number is valid")
elif Phone_number1[0]=="+":
    if Phone_number1[1:].isdigit():
        print("Phone number is valid")
    else:
        print("Phone number is not valid")

'''It should not contain spaces (or remove them first).
It should contain only digits, except possibly a leading +.
It should have a reasonable length (usually 7–15 digits).
If it starts with +, it should be followed only by digits.
It should not contain letters or special characters like @, #, _, etc'''


# Hide the middle characters of a string with *.
# Generate initials from a full name.
# Convert a sentence to camelCase.
# Convert camelCase to snake_case.
# Count the frequency of each word in a sentence.
# Find the longest palindrome inside a string.
# Build a simple password-strength checker.
# Build a mini text analyzer that displays:
