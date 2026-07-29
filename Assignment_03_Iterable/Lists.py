# exercise 01) Reverse a list without using reverse() or slicing ([::-1]).
list1=["a","b","c","d","e"]
reversed_list=[]
x=len(list1)
n=0
while x>n:
    n=n+1
    reversed_list.append(list1[-n])
print(reversed_list)



# exercise 02) Find the largest number in a list without max() and  min()

numbers=[10,2,4,4,9,9,7,8,10,0]
max_num=0
min_num=sum(numbers)

for i in numbers:
    if i>max_num:
        max_num=i
    if i<min_num:
        min_num=i

print("maximum number is",max_num)
print("minimum number is",min_num)


# exercise 03) Count how many times a number appears.
uniq_num=set(numbers)
for i in uniq_num:
    print(f"number of {i} is {numbers.count(i)}")


# exercise 04) Remove all occurrences of a given number.
print("the list without occurrences of given numbers  ",list(uniq_num))


# exercise 05) Rotate a list right by one position.
right_list=[numbers[-1]]
for i in numbers[:-1]:
    right_list.append(i)
print(f"{numbers} list right by one position is {right_list}")


# exercise 06) Rotate a list right by one position.
left_list=[numbers[1]]
for i in numbers[2:]:
    left_list.append(i)
left_list.append(numbers[0])
print(f"{numbers} list left by one position is {left_list}")



# exercise 07) Remove duplicate values while keeping the first occurrence.



# Merge two lists without using +.
# Split a list into even and odd numbers.
# Find the common elements of two lists.
# Find elements present in the first list but not the second.
# Check whether two lists contain the same elements (order doesn't matter).
# Move all zeros to the end.
# Find the index of every occurrence of a value.
# Find the average of a list.
# Replace every negative number with 0.
# Insert a number into a sorted list while keeping it sorted.
# Advanced
# Find the longest consecutive increasing sequence.
# Find the first repeating element.
# Find the first non-repeating element.
# Find all pairs whose sum equals a target.
# Rotate a list k times.