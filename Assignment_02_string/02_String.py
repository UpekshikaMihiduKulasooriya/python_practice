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

# exercise 34) Print characters at even indexes.
for i in name[::2]:
    print(i)

# exercise 35) Print characters at odd indexes.
for i in name[1::2]:
    print(i)

# exercise 36) Remove all spaces.
print("remove space of the name",name.replace(" ",""))

# exercise 37) Check whether the input is empty.
A=input("enter your name :")
if len(A)==0:
    print("your name is empty")
else:
    print("your name is not empty")

# exercise 38) Print the first and last characters.
print("1st letter of name is ",A[0])
print("last leter of name is  ",A[-1])

# exercise 39) Print the middle character(s).
import math
x=math.ceil(len(A)//2)
print("last leter of name is  ",A[x])
if len(A)%2==0:
    print("middle letters of the name is  ",A[x-1],A[x],sep=" ,")
else:
    print("middle letter of the name is  ",A[x])


# exercise 40) Use split() , join() ,strip() , lstrip() ,rstrip(),replace(),find(),index(),count() ,
# startswith() ,endswith(), isalpha(), isdigit(), isalnum(), isspace(), islower(),isupper(),swapcase() ,casefold().
str1=" I love roses very much "
print("split word in str1 -",str1.split())#['I', 'love', 'roses', 'very', 'much']

print("put __ after every letter of str1 ; ","__".join(str1)) #I__ __l__o__v__e__ __r__o__s__e__s__ __v__e__r__y__ __m__u__c__h

print(str1.strip())

print(str1.lstrip())

print(str1.rstrip())

print("replace love with hate",str1.replace("love","hate"))

print("find where the love is  in str1 :" ,str1.find("love"))#it says where love is and the index of l

print("what is the index of o :",str1.index("o"))#index of 1st "o"

print("how many \"o\" in str1 :",str1.count("o"))

print("str1 is stars with \"lo\" :",str1.startswith("lo"))
print("str1 is stars with \"I\" :",str1.startswith(" I"))

print("str1 is end with \"lo\" :",str1.endswith("lo"))
print("str1 is end with \"ch \" :",str1.endswith("ch "))

print("str1 is fully charactor without any space  :",str1.isalpha())
print("str1 is fully digits :",str1.isdigit())

print("str1 is with charactor and digits without space and any simble :",str1.isalnum())

print("str1 have space between every letter :",str1.isspace())#Checks if every character is a whitespace

print("str1 has all lower case charactors :",str1.islower())

print("str1 has all upper case charactors :",str1.isupper())

print("str1 change upper case to lower case ,lover case to upper case",str1.swapcase())

a="Apple"
b="APPLE"
print("a and b is the same word :",a.casefold()==b.casefold())#casefold make the string to a lower case . this mostly uses for compair string when we should not care the case.


