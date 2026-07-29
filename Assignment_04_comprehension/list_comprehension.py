# exercise 01) Create a list of numbers from 1 to 20.
List_number=[x for x in range(1,21)]
print("numbers from 1 to 20 ",List_number)


# exercise 02) Create a list of squares from 1 to 10.
Square_number=[x**2 for x in range(1,11)]
print("squares from 1 to 10 " ,Square_number)


# exercise 03) Create a list of cubes from 1 to 10.
Cube_numbers=[x**3 for x in range(1,11)]
print("cubes from 1 to 10 " ,Cube_numbers)

# exercise 04) Create a list of even numbers from 1 to 50.
Even_numbers=[x for x in range(1,51) if x % 2 == 0]
print("Even numbers from 1 to 50 " ,Even_numbers)

# exercise 05) Create a list of odd numbers from 1 to 50.
Odd_numbers=[x for x in range(1,51) if x%2 != 0]
print("Odd numbers from 1 to 50 " ,Odd_numbers)

# exercise 06) Create a list containing the length of each word in a list.
colors = [" red ", " blue ", " green ", " yellow ", " black "]
len_words=[len(word) for word in colors]
print("length of the words  ",len_words)

# exercise 07) Convert every string in a list to uppercase.
Upper_colors=[x.upper()for x in colors]
print(" colors list from uppercase ",Upper_colors)

# exercise 08) Convert every string in a list to lowercase.
lower_colors=[x.lower() for x in colors]
print(" colors list from lowercase ",lower_colors)


# exercise 09) Remove leading and trailing spaces from every string.
colors2=[x.strip() for x in colors]
print(" remove leading and trailing spaces from every string ",colors2)


# exercise 10) Create a list of the first letter of every word.
First_letters=[x[0] for x in colors]
print("first letters in colors list ",First_letters)


# exercise 11) Create a list of numbers divisible by 3 between 1 and 100.
numbers_divisible_by3=[x for x in range(1,101) if x % 3 == 0]
print("numbers divisible by 3 ",numbers_divisible_by3)


# exercise 12) Create a list of numbers divisible by both 3 and 5.
Numbers_divisible_by3_5=[x for x in range(1,101) if (x % 5 == 0 and x % 3 == 0) ]
print("numbers divisible by 3,5 ",Numbers_divisible_by3_5)


# exercise 13) Create a list of all vowels in a string.
vowels=["a","e","i","o","u"]
str1="i love python very much"
vowels_str=[x for x in str1 if x in vowels]
print(" all vowels in a string  ",vowels_str)


# exercise 14) Create a list of ASCII values for every character.
char=["a","b","c","f","e","k","k","i","o","u"]
ascii_values=[ord(x) for x in char]
print("ASCII values in char ",ascii_values)


# exercise 15) Create a list of characters from a string.
text = "  My cat thinks she pays the rent!  "
char=[x for x in text]
print("characters in text ",char)


# exercise 16) Reverse every word in a list.
pets = ["Dog", "Cat", "Hamster", "Parrot", "Goldfish", "Turtle", "Rabbit"]
reverse_pets=[pet[::-1] for pet in pets]
print("reversed pets ",reverse_pets)

# exercise 17) Store only positive numbers from a list.
numbers = [5, -3, 12, -8, 7, -1, 0, 15, -10]
positive_number=[x for x in numbers if x > 0]
print("positive numbers ",positive_number)


# exercise 18) Store only negative numbers.
negative_number=[x for x in numbers if x < 0]
print("negative numbers ",negative_number)

# exercise 19) Store numbers greater than 100 from a list of numbers.
numbers=[10,200,43,900,809,123,4,345,3,4,243,23]
number_100=[x for x in numbers if x>100]
print("numbers bigger than 100 ",number_100)

# exercise 20) Store words longer than five letters.
fruits = ["apple", "banana", "orange", "mango", "grape","kiwi", "pineapple", "watermelon", "papaya", "peach"]
longer_than_5=[fruit for fruit in fruits if len(fruit) > 5]
print("words longer than five letters  ",longer_than_5)


# exercise 21) Store words that start with a vowel.
start_with_vowels=[fruit for fruit in fruits if fruit[0] in "aeiou"]
print("words that start with a vowel  ",start_with_vowels)


# exercise 22) Store words ending with "ing".
words=["eat","sleep","nag","nap","tell"]
word_ing=[word+"ing" for word in words]
print("words ending with ing  :",word_ing)


# exercise 23) Store palindromes from a list.
words = ["level", "python", "madam", "computer", "radar", "banana", "racecar", "apple",]
palindrom_words=[word for word in words if word[::-1] == word ]
print("words palindrom  ",palindrom_words)


# exercise 24) Store prime numbers between 1 and 100.
prime_numbers = [x for x in range(2, 101) if all(x % y != 0 for y in range(2, x))]
print("prime numbers ",prime_numbers)

# exercise 25) Store Fibonacci numbers less than 1000.
# exercise 26) Flatten a nested list.
# exercise 27) Flatten a matrix into a single list.
# exercise 28) Create all possible pairs from two lists.
# exercise 29) Create multiplication table pairs (1–10).
# exercise 30) Create coordinates (x, y) where x != y.
# exercise 31) Remove duplicate words while keeping order (challenge).
# exercise 32) Create a list of every second character in a string.
# exercise 33) Create a list of words without punctuation.
# exercise 34) Create a list of digits found in a sentence.
# exercise 35) Convert a list of numeric strings into integers.