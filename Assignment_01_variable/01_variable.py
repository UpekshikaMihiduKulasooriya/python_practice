# Exercise 1.variable called name and store your name.
name="Upekshika Mihidu Kulasooriya"

# Exercise 2.a variable age and store your age.
age=20

# Exercise 3.Print both variables.
print(name)
print(age)

# Exercise 4.Store your height in a variable.
Hight_Cm=163

# Exercise5.Store whether you like Python (True or False).
like_python=True

# Exercise6.Create three variables in one line.
a,b,c=3,4,5
e,f,g="A","B","C"
i,j,k=1,"A",3 #can create both int and str together
"""
print(a)
print(b)
print(c)
print(e)
print(f)
print(g)
print(i)
print(j)
print(k)
to check where i can access to each variable i create seperatly
"""

# Exercise 7.Swap the values of two variables.
(a,b)=(b,a)
print(a)
print(b)#to check . a,b was 3,4

# Exercise 8.Find the type of  variables using type().
print(f"type of a is {type(a)}")
print(f"tupe of b is {type(b)}")
print(f"type of c is ",type(c))#print value using both methods
print("type of e is",type(e))
print("type of f is",type(f))
print("type of g is",type(g))
print("type of i is",type(i))
print("type of j is",type(j))
print("type of k is",type(k))

# Exercise 9.Convert a string "25" into an integer.
S1="25"
S1_int=int(S1)
print(type(S1_int))

# Exercise 10.Convert an integer 50 into a string.
Int_1=50
Str_int_1=str(Int_1)
print(type(Str_int_1))

# Exercise 11.Add two variables together.
x=a+b
print("addition of a,b is",x)

# Exercise 12.Multiply two variables.
y=a*b
print("multiplication of A,b is ",y)

# Exercise 13.Ask the user for their name and print it.
your_name=input("enter your name ")
print("your name is",your_name)

# Exercise 14.Ask the user for their age and print it.
your_age=int(input("enter your age "))
print("your age is ",your_age)

# Exercise 15.Calculate the user’s birth year from their age.
this_year=int(input("enter this year "))
birth_year=this_year-your_age
print("birth year is ",birth_year)