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
l1 = [10, 20, 30, 40, 50]
l2 = [60, 70, 80, 90, 100]
def merge(list1,list2):
    return list1+list2
print("merge two list is ",merge(l1,l2))

# Find common elements.
list1=[1,2,3,2,4,3]
list2=[3,4,3,6,4,6]
def common(list1,list2):
    common = []

    for i in list1:
        if i in list2:
            common.append(i)

    return common
print("common element in list1 and list two are ",common(list1,list2))


# Find unique elements.
list1=[1,2,2,3,2,3,4,1,5,6,5,6,7,8,9]
def unique(l1):
    unique = []
    for i in l1:
        if l1.count(i)==1:
            unique.append(i)
    return unique

print("unique element in list1 is ",unique(list1))


# Count how many times each element appears.
list1=[10,20,10,20,30,60,30,40,50]
def count_elements(l):
    number_of_elements ={}
    s1=set(l)
    for i in s1:
        number_of_elements[i]=l.count(i)
    return number_of_elements
print("number of elements in list1 is ",count_elements(list1))


# Check if a number is prime.
def is_prime(n):

    if n <= 1:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


print("10 is a prime number  ",is_prime(10))


# Print all prime numbers between two numbers.
def prime(start, end):
    prime=[]
    for num in range(start, end + 1):

        if num <= 1:
            continue

        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            prime.append(num)
    return prime

print("prime numbers between 1,30 is  ",prime(1, 30))


# Generate the Fibonacci sequence.
def fibonacci(n):
    a=0
    b=1
    fibonacci=[]
    for i in range(n):
        fibonacci.append(a)
        a,b=b,a+b
    return fibonacci
print("fibonacci numbers ", fibonacci(10))


# Check whether a year is a leap year.
def leap_year(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return "a leap year"
    return "not a leap year"


print("1900 is  ", leap_year(1900))
print("2400 is  ", leap_year(2400))


# Find the Greatest Common Divisor (GCD).
'''def GCD(a,b):
    A=[]
    B=[]
    C=[]
    d=0
    for i in range(1,a+1):
        if a%i==0:
            A.append(i)
    for i in range(1,b+1):
        if b%i==0:
            B.append(i)
    for i in A:
        if i in B:
            C.append(i)

    return max(C)
    '''
def GCD(a,b):
    while b!=0:
        a,b=b,a%b #Euclidean Algorithm.
    return a
print("CCD of 12,16  is ", GCD(12,16))


# Find the Least Common Multiple (LCM).
def LCM(a,b):
    return (a*b)/GCD(a,b)
print("LCM of 12,16 is ",LCM(12,16))


# Build a simple calculator using functions (+, -, *, /, %).

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

num1 = float(input("Enter first number: "))
op = input("Enter operator (+, -, *, /): ")
num2 = float(input("Enter second number: "))

if op == "+":
    print(add(num1, num2))
elif op == "-":
    print(subtract(num1, num2))
elif op == "*":
    print(multiply(num1, num2))
elif op == "/":
    print(divide(num1, num2))
else:
    print("Invalid operator")