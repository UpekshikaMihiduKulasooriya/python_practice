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



# exercise 03) Generate name with initials from a full name.
name = input("Enter your fullname name: ")
L_name=name.split()
L_initials=[]
initials=""

for i in L_name[:-1]:
    L_initials.append(i[0])

initials=".".join(L_initials)

print(initials.upper()+"."+L_name[-1].title())


# exercise 04) Convert a sentence to camelCase.
sentence = "The quick brown fox jumps over the lazy dog"
camelcase_sentence =(sentence.title()).replace(" ","")
print(camelcase_sentence)

# exercise 05) Convert camelCase to snake_case.
camelcase_sentence="TheQuickBrownFoxJumpsOverTheLazyDog"
Snake=camelcase_sentence[0]
for i in camelcase_sentence[1:]:
    if i.isupper():
        Snake=Snake+"_"+i
    else:
        Snake=Snake+i
print(Snake)

# exercise 06) Count the frequency of each word in a sentence.
Sentence1="apple banana apple orange banana apple"
s=set(Sentence1.split())
for i in s:
    print(f"number of {i} in sentence1",Sentence1.count(i))