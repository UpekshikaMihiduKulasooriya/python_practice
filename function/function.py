# Create a function that prints "Hello World".
def hello():
    print("hello world")
hello()

# Create a function that prints your name.
def name():
    print("Madara Upekshika Harshani")
name()

# Create a function that prints your favorite color.
def Favorite_color():
    print("red ")
Favorite_color()

# Create a function that prints numbers from 1 to 10.
def numbers():
    numbers=[]
    for i in range(1,11):
        numbers.append(i)
    print(numbers)
numbers()

# Create a function that prints numbers from 10 to 1.
def numbers():
    numbers=[]
    for i in range(10,0,-1):
        numbers.append(i)
    print(numbers)
numbers()


# Create a function that prints all even numbers from 1 to 20.
def even():
    even_numbers=[]
    for i in range(1,21):
        if i % 2 == 0:
            even_numbers.append(i)
    print(even_numbers)
even()


# Create a function that prints all odd numbers from 1 to 20.
def odd():
    odd_numbers=[]
    for i in range(1,21):
        if i % 2 != 0:
            odd_numbers.append(i)
    print(odd_numbers)
odd()


# Create a function that prints the multiplication table of 5 from 1 to 20.
def multiplication_of_5():
    multiplication_numbers=[]
    for i in range(1,21):
        multiplication_numbers.append(i*5)
    print(multiplication_numbers)
multiplication_of_5()


# Create a function that prints 10 stars (**********).
def star():
    print("*"*10)
star()

# Create a function that prints a square pattern of stars.
def square(x):
    for i in range(1,x):
        print("* "*x)
square(5)

# Create a function that prints your name five times.
def name_5_times():
    print("madara upekshika Harshani\t,"*5)
name_5_times()

# Create a function that prints numbers divisible by 3 from 1 to 20.
def divisible_by_3():
    divisible_numbers=[]
    for i in range(1,21):
        if i%3==0:
            divisible_numbers.append(i)
    print(divisible_numbers)
divisible_by_3()


# Create a function that prints numbers divisible by 5.
def divisible_by_5():
    divisible_numbers=[]
    for i in range(1,21):
        if i%5==0:
            divisible_numbers.append(i)
    print(divisible_numbers)
divisible_by_5()


# Create a function that prints the alphabet from A to Z.
def alphabet():
    alphabet=[]
    for i in range(65,91):
        alphabet.append(chr(i))
    print(alphabet)
alphabet()


# Create a function that prints the ASCII values of A–Z.
def ascii():
    ascii={}
    for i in range(65,91):
        ascii[i] = chr(i)
    print(ascii)

ascii()


# Greet a person by name.
def greeting(name):
    print("hello " + name)
greeting("madara")


# Print a person's age.
def age(x):
    print("your age is ",x)
age(31)


# Add two numbers.
def add(a,b):
    print(a+b)
add(2,3)


# Find the cube of a number.
def cube(x):
    return (x**3)
print("cube of 5 is",cube(5))


# Print the multiplication table of any number.
def multiplication_table(x):
    table={}
    for i in range(1,11):
        table[f"{i} * {x}"]=i*x
    print("multiplication of 5 ",table)
multiplication_table(5)


# Print a rectangle using rows and columns.
def rectangle(x,y):
    for i in range(1,x+1):
        print("* " *y)
rectangle(3,4)


# Print a triangle using a height.
def triangle(height):
    for i,j in zip(range(1, height + 1),range(height,0,-1)):
        print(" "*j,"* " * i)

triangle(5)


# Find the larger of two numbers.
def large(a,b):
    if a>b:
        return (f"{a} is bigger than {b}")
    else:
        return (f"{b} is smaller than {a}")
print(large(3,4))


# Swap two numbers.
def swap(a,b):
    a,b=b,a
    return (a,b)
print("swap  3,4 " ,swap(3,4))


# Return the sum of two numbers.
def sum(a,b):
    return (a+b)
print(sum(3,4))


# Return the difference of two numbers.
def difference(a,b):
    return a-b
print(difference(5,4))


# Return the product of two numbers.
def product(a,b):
    return a*b
print(product(3,4))


# Return the quotient of two numbers.
def quotient(a,b):
    return a//b
print(quotient(15,4))


# Return the square of a number.
def squre(a):
    return a**2
print(f"squre of {5}",squre(5))


# Return the cube of a number.
def cube(a):
    return a**3
print("cube of 5 is ",cube(5))

# Return the absolute value without using abs().
def absolute(a):
    if a>0:
        return a
    else:
        return -a
print("absolute of -1 is  ",absolute(-1))

# Return the maximum of two numbers.
def max(a,b):
    if a>b:
        return a
    else:
        return b
print("max of  is  ",max(2,3))



# Return whether a number is positive or negative.
def is_positive(a):
    if a>0:
        return "positive"
    else:
        return "negative"
print(f"-10 is {is_positive(-10)} number")



# Return the factorial of a number.
def factorial(n):
    factorial=1
    for i in range(1,n+1):
        factorial*=i
    return factorial
print("factorial of 5 is  ",factorial(5))


