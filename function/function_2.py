# Count vowels.
str1="I told my computer I needed a break. Now it won't stop sending me KitKat ads."

def count_vowels(string):
    count = 0
    for i in string:
        if i in "aeiouAEIOU":
            count=count+1
    return count

print("number of vowels in str1 is ",count_vowels(str1))


# Count consonants.
def count_consonant(string):
    count = 0
    for i in string:
        if i not in "aeiouAEIOU":
            count=count+1
    return count
print("number of consonant in str1 is ",count_consonant(str1))

# Count spaces.
def count_space(string):
    count = 0
    for i in string:
        if i in " ":
            count=count+1
    return count
print("number of space in str1 is ",count_space(str1))

# Count words.
def count_words(string):
    return len(string.split())
print("number of words in str1 is ",count_words(str1))

# Reverse a string.
def reverse_string(string):
    return string[::-1]
print("reverse string is ",reverse_string(str1))


# Check if a string is a palindrome.
def palindrome(string):
    return string[::-1] == string
print("str1 is palindrome ",palindrome(str1))


# Convert to uppercase.
def uppercase(string):
    return string.upper()
print("uppercase is ",uppercase(str1))


# Convert to lowercase.
def lowercase(string):
    return string.lower()
print("lowercase is ",lowercase(str1))

# Capitalize each word.
def capitalize(string):
    return string.capitalize()
print("capitalize is ",capitalize(str1))

# Count a specific character.
def capitalize(string,char):
    return string.count(char)
print("number of letter i in str1 is ",capitalize(str1,"i"))

# Remove spaces.
def remove_space(string):
    return string.replace(" ","")
print("remove space is ",remove_space(str1))

# Replace one word with another.
def replace(string,old,new):
    return string.replace(old,new)
print("after replace now with leter is ",replace(str1,"Now","later"))


# Find the longest word.
def longest(string):
    count = 0
    longest = ""
    split_string = string.split()
    for i in split_string:
        if count<len(i):
            count=len(i)
            longest=i
    return longest
print("longest word  is ",longest(str1))

# Find the shortest word.

def sortest(string):
    count=len(string)
    sortest=""
    split_string = string.split()
    for i in split_string:
        if count>len(i):
            count=len(i)
            sortest=i
    return sortest
print("sortest word is ",sortest(str1))


# Check if two strings are anagrams.
str1='vile'
str2='evil'
def anagram(string1,string2):
    if set(string1)==set(string2):
        return True
    else:
        return False
print("str1 and str2 is anagram -- ",anagram(str1,str2))


# Sort a list without sort().
def sort_string(string):
    return "".join(sorted(string))

word = "python"
print("sorted string is  ",sort_string(word))

# Merge two lists.

# Find common elements.
# Find unique elements.
# Count how many times each element appears.

# Check if a number is prime.
# Print all prime numbers between two numbers.
# Generate the Fibonacci sequence.
# Check whether a year is a leap year.
# Find the Greatest Common Divisor (GCD).
# Find the Least Common Multiple (LCM).
# Check if a number is an Armstrong number.
# Check if a number is a Perfect number.
# Find all divisors of a number.
# Build a simple calculator using functions (+, -, *, /, %).