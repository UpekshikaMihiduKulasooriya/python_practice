# exercise 01) Create a string containing your name.
from shlex import split

name="Upekshika Mihidu kulasooriya"

# exercise 02) Print the string.
print(name)

# exercise 03) Find the length of a string.
print("length of name:",len(name))

# exercise 04) Print the first character.
print("first charactor of yout name is ",name[0])

# exercise 05) Print the last character.
print("last charactor of yout name is ",name[-1])

# exercise 06) Print the second character.
print("second charactor of your name is ", name[1])

# exercise 07) Print the first five characters.
print("1st 5 charactor of your name is ", name[:5])

# exercise 08) Print the last three characters.
print("last three charactors of your name is ",name[-3:])

# exercise 09) Reverse a string.
print("reverse of your name is ",name[::-1])

# exercise 10) Convert a string to uppercase.
Upper_name=name.upper()
print("your name from upper case ",Upper_name)

# exercise 11) Convert a string to lowercase.
Lower_name=name.lower()
print("your name from lower case ",Lower_name)

# exercise 12) Capitalize the first letter.
Capitalize_name=name.capitalize()
print("your name with 1st letter capitalized ",Capitalize_name)

# exercise 13) Convert every word to title case.
Title_name=Upper_name.title()
print("your name with beginning of the each word capitalized ",Title_name)

# exercise 14)Remove spaces from both ends.
print("remove space from the name ",name.strip())

# exercise 15) Replace one word with another.
name="madara "+name[10:]
print("your new name is ",name)

'''L_name=split(name)
L_name[0]="madara"
print(" ".join(L_name))'''

# exercise 16) Check if a string starts with a given letter.
print("your name starts with \"ma\"  -",name.startswith("ma"))
print("your name ends with \"ka\"  -",name.endswith("ka"))

# exercise 17) Check if a string ends with a given letter.
print("your name ends with \"ka\" ",name.endswith("ka"))
print("your name ends with \"ya\"  -",name.startswith("ya"))

# exercise 18) Count how many times a character appears.
print("number of \"a\" in the name",name.count("a"))

# exercise 19) Find the index of a character.
print("index of \"a\" in the name",name.index("a"))#this one get the index of the 1st a

# exercise 20) Check whether a word exists in a string.
print("name madara is a part of your name - ","madara" in name)

# exercise 21) Ask the user for their name.
name1=input("enter your name - ")

# exercise 22) Print a greeting using their name.
print(f"hello {split(name1)[0]}")

# exercise 23) Ask for first and last name and join them.
first_name=input("enter your first name - ")
last_name=input("enter your last name - ")
full_name=first_name+" "+last_name
print("your name is ",full_name)

# exercise 24) Print the full name in uppercase.
Full_name_uppercase=full_name.upper()
print("your name in uppercase ",Full_name_uppercase)

# exercise 25) Print the full name in lowercase.
print("your name in lowercase ",Full_name_uppercase.lower())

# exercise 26) Count the number of letters in the name.
print("number of letter in your name - ",len(full_name))

# exercise 27) Count the number of words.
words=full_name.split()
print("number of words in your name -",len(words))

# exercise 28) Replace spaces with hyphens.
full_name1=full_name.replace(" ","_")
print("your name is ",full_name1)

# exercise 29) Reverse the entered name.
reverse_full_name=full_name[::-1]
print("your name is ",reverse_full_name)

# exercise 30) Check whether the name contains the letter "a".
print("\"a\" in your name  -", "a" in full_name)

# exercise 31) Count vowels in the name.
name="madara upekshika harshani"
vowels="aeiou"
count=0
for i in name:
    if i in vowels:
        count=count+1
print(count)

# exercise 32) Count consonants.
number_of_consonants=len(name)-count
print(number_of_consonants)

# exercise 33) Print every character on a new line.
print("name each letter in a new line","\n".join(name))

# exercise 34) Print every second character.

# exercise 36)Print characters at even indexes.
# exercise 37)Print characters at odd indexes.
# exercise 38)Remove all spaces.
# exercise 39)Check whether the input is empty.
# exercise 40)Print the first and last characters.
# exercise 41)Print the middle character(s).
# exercise 42)Level 3 – String Methods (41–60)
# exercise 43)Use split().
# exercise 44)Join words using join().
# exercise 45)Use strip().
# exercise 46)Use lstrip().
# exercise 47)Use rstrip().
# exercise 48)Use replace().
# exercise 49)Use find().
# exercise 50)Use index().
# exercise 51)Use count().
