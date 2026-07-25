# exercise 01) Print every character using a for loop.
Str2="I Love Python 123"
x=len(Str2)
for i in range(0,x):
    print(Str2[i])

# exercise 02) Print every character using a while loop.
print("\n")
n=0
while x>n:
    print(Str2[n])
    n+=1

# exercise 03) Count vowels ,consonants, digits, spaces,
# uppercase letters ,lowercase letters and print them.
vowels="aeiou"
digit1="1234567890"
v=0#number of vowels
V=[]#vowels are
c=0#number of consonants
C=[]#consonants
d=0#number of digits
D=[]#digits are
u=0#number of upper case
U=[]#upper case are
l=0#number of lower case
L=[]#lower case are
for i in Str2:
    if i in vowels:
        v=v+1#v is number of vowels
        V.append(i)
    else:
        c=c+1#count consonants
        C.append(i)
    if i in digit1:
        d=d+1
        D.append(i)
    if i.isupper():
        u=u+1
        U.append(i)
    if i.islower():
        l=l+1
        L.append(i)

print("number of vowels is  :",v)
print("vowels are  :",V)
print("number of consonants is  :",c)
print("number of consonants are  :",C)
print("number of spaces is :",Str2.count(" "))
print("number of digits is  :",d)
print("number of digits are  :",D)
print("number of uppercase letters  :",u)
print("number of uppercase letters are  :",U)
print("number of lowercase letters  :",l)
print("number of lowercase letters are  :",L)


# exercise 04) Remove all vowels.
L1=list(Str2)
R1= [i for i in L1 if i not in V]
S1="".join(R1)#string without vowels
print("Str1 is without vowels are :",S1)

# exercise 05) Remove all digits.
R2=[i for i in Str2 if i not in D]#string without digits
S2="".join(R2)
print("Str2 is without digits are :",S2)

# exercise 06) Reverse a string without slicing.
x=len(Str2)
n=1
L3=[]
while x>=n:
    L3.append(Str2[-n])
    n=n+1
S3="".join(L3)#i use an list without printing inside the loop cz i want output in an one line
print("reverse of Str2 is :",S3)


# exercise 07) Check whether a string is a palindrome.
text = "tattarrattat"

if text == text[::-1]:
    print("text is Palindrome")
else:
    print("text is not a palindrome")

# exercise 08) Count the frequency of every character,most common character,
# the least common character
Set1=set(text)
list1=list(Set1)
max_count=0
most_common=""
min_count=len(list1)
least_common=""
for i in list1:
    print(f"number of {i} is :",text.count(i))
    if text.count(i)>max_count:
        max_count=text.count(i)
        most_common=i
    if text.count(i)<min_count:
            min_count=text.count(i)
            least_common=i
print(f"Most common is  {most_common}")
print(f"least commom is {least_common}")

# exercise 09) the longest word and shortest word in a string.
# Count the number of words.
String1= "I love Python and i  want you to love Python too"
longest=0
shortest_word=""
longest_word=""
word=String1.split()
shortest=len(String1)
for i in word:
    if len(i)>longest:
        longest=len(i)
        longest_word=i
    if len(i)<shortest:
        shortest=len(i)
        shortest_word=i
print("longest word is ",longest_word)
print("shortest word is ",shortest_word)
print("number of words are ",len(word))

# Reverse every word individually.
print("reverse every word ", String1[::-1])

# Reverse the order of words.
print("reverse order of the words ",word[::-1])

# Find the first non-repeating character.
for i in String1:
    if String1.count(i) == 1:
        print("first non-repeating character is ",i)
        break
# Find the first repeating character.
for i in String1:
    if String1.count(i) > 1:
        print("first non-repeating character is ",i)
        break

