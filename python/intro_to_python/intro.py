import requests;

print(2 + 3)   # addition(+)
print(3 - 1)   # subtraction(-)
print(2 * 3)   # multiplication(*)
print(3 + 2)   # addition(+)
print(3 - 2)   # subtraction(-)
print(3 * 2)   # multiplication(*)
print(3 / 2)   # division(/)
print(3 ** 2)  # exponential(**)
print(3 % 2)   # modulus(%)
print(3 // 2)  # Floor division operator(//)

# Checking data types
print(type(10))                  # Int
print(type(3.14))                # Float
print(type(1 + 3j))              # Complex
print(type('Asabeneh'))          # String
print(type([1, 2, 3]))           # List
print(type({'name': 'Asabeneh'}))  # Dictionary
print(type({9.8, 3.14, 2.7}))    # Tuple

## Type casting - Converting data types to another data type
# Int to float
num_int = 10
num_float = float(num_int)
print(num_float)

# Float to int (Number gets rounded down)
num_float_example = 9.8
num_int_example = int(num_float_example);
print(num_int_example)

# string to float back to string
num_str = '10.6'
num_float = float(num_str)
print(num_float)
str_float = str(num_float)
print(str_float)

# str to list
first_name = "Mohamed"
first_name_list = list(first_name)
print(first_name_list)

## Operators 
print('3 is 2', 3 == 2)
print('3 is not 2', 3 != 2)
print('Hello is in Hello World', "Hello" in "Hello World")
print('1 is in the list', 1 in [1,2,3,4])
print('1 is not in the list', 1 not in [2,4,6,8])


## Functions
def hello_world():
    print("Hello, world!")

def say_greeting(name, greeting="Hello"):
    print(f"{greeting}, {name}")


# Never use mutable types list lists as a default argument
def add_five_to_list(my_list=[]):
    my_list.append(5)
    return my_list

print(add_five_to_list())
print(add_five_to_list())
print(add_five_to_list())

# my_list is now [5,5,5] instead of [5]


### Lists

# We can create list a few different ways
new_list = list()
new_lister = []
print(len(new_list))

# We can update an element at a certain index
names = ["Mad", "Max", "Road"]
names[2] = "Street"
print(names)

# We can sort by use the built-in sorted() method call
# This will return a new list, sorted in asc/dsc order
# Or use sorted(list, reverse=True) to sort the list in reverse

lottery_numbers = [1, 3, 3241, 34, 11]
sorted_lottery = sorted(lottery_numbers)
print(sorted_lottery)
reverse_sorted_lottery = sorted(lottery_numbers, reverse=True)
print(reverse_sorted_lottery)

# We can also call sorted() on the list itself to sort it in place
numbers = [1,34, 67, 21, 12]
numbers.sort()
print(numbers)

# list.insert(position, item) inserts a item into the list at a given position
numbers.insert(1, 8)
print(numbers)

# list.remove(item) removes the first instance of an items
students = ["Nina", "Max", "Rose", "Max"]
students.remove("Max")
print(students)

# list.pop() will remove the last item, list.pop(index) will remove the item at that index
# pop() will also return the item that was in that position
max = students.pop()
nina = students.pop(0)
print(students)


### Tuples

# Creation of a tuple
student_tuple = ("Marcy", 8, "History", 3.5)

# Tuples are immutable, so we can read from them but not change them
print(student_tuple[0])
# TypeError: 'tuple' object does not support item assignment
# student_tuple[0] = "Bob"

name, age, subject, grade  = student_tuple
print(f"Name: {name}, Age: {age}, Subject: {subject}, Grade: {grade}")

### Sets

# Sets are a data-type that allow other immutable data types to be stored in an
# unsorted fashion. An item can only be contained in a set once. It's very fast 
# testing to see if an element is in a set or not. Along with powerful set operations 
# like union, difference, intersection

# Creation
my_set = {"Name", "First", "Age"}
print(type(my_set))

# Sets can used to eliminate duplicates from a list
# This removes the ordering but removes the duplicate as well
colors = ["Red", "Yellow", "Red", "Green"]
color_set = set(colors)
print(color_set)

# We can remove items from a set by called set.discard(item)
color_set.discard("Yellow")
print(color_set)

# Set allows quick operations to compare items between two sets
# set1.union(set2) - Creates a new set with all items from both set1 and set2
# set1.intersection(set2) - Creates a new set with only items in both set1 and set2
# set1.difference(set2) - Creates a new set with items are not in both set1 and set2

rainbow_colors = {"Red", "Orange", "Yellow", "Green", "Blue", "Violet"}
favorite_colors = {"Blue", "Pink", "Black"}

# Union - Should return a set with all colors in both sets
rainbow_colors.union(favorite_colors)
# We can use the | operator for unions
print(rainbow_colors | favorite_colors)

# Intersection - Should return a set with only shared colors from both sets
rainbow_colors.intersection(favorite_colors)
# We can use the & operator for intersections
print(rainbow_colors & favorite_colors)

# Difference - Should return a set with only items that aren't in both sets
rainbow_colors.difference(favorite_colors)
# We can use the ^ operator for difference
print(rainbow_colors ^ favorite_colors)


### Dictionaries
# Dictionaries allow us to store data in key,value pairs. They can be mutable but the 
# keys themselves can only be immutable types.
# Looking for a key in a large dictionary is very fast

nums = {1: "one", 2: "two", 3: "three"}
# Immutable keys include strings, numbers or even tuples
student_dict = {("Mohamed", 25, 6.5): "Figure"}
print(student_dict)
print(student_dict[("Mohamed", 25, 6.5)])
print(student_dict.get(("Mohamed", 25, 6.5)))
# If we try to access a dict with my_dict[key] and the key isn't present
# Python will throw a KeyError: '4'
# print(student_dict[4])

# Using my_dict.get(key) will return a None type is the no value is returned
print(student_dict.get(5))
# We can also set a default in case no value is returned
print(student_dict.get(5, "default"))

## Adding/Removing items in a Dictionary
nums[4] = "four"
print(nums)
nums[4] = "overwritten"
print(nums)
# Check if key is in the dictionary
print(4 in nums)

# We can update items in a dictionary with items from another dictionary
# This will merge the two dictionaries together
colors = {"R": "red", "G": "green"}
numbers = {1: "one", 2: "two"}
colors.update(numbers)
print(colors)

## Complex Dictionaries
food = {"Green": ["Spinach"], "Red": ["Apples", "Tomatoes", "Peppers"]}
print(food)

# food.keys() Gets all the keys in the food dictionary
print(food.keys())

# food.values() Gets all the values of the food dictionary
print(food.values())

# food.items() Gets all the (key,value) pairs in a dictionary
# Returns a view that yields a list of tuples (key, value)
print(food.items())
print(list(food.items()))

### Boolean Logic

## Numbers
# Integer 0 is always false, while other numbers, including negative numbers are true
print(bool(0))
print(bool(1))
print(bool(-1))

## Sequences 
# Empty sequences in python always evaluate to false, including empty strings
print(bool(""))
print(bool([]))
print(bool(set()))
print(bool({}))
print(bool())

# Sequences with atleast one value will evaulate to True
print(bool("Hello"))
print(bool([1]))
print(bool({1}))
print(bool({"1" : 1}))

# The None type in Python represents nothing, no returned value
# This has a boolean value of False
print(bool(None))

## Identity
# The "is" operator checks to see if two compared objects are stored in the same location
# in memory.

a = [1,2,3]
b = [1,2,3]
a == b # This tests for equality, a and b contains the same elements
a is b # This tests for identity, a and b are NOT the same object in memory.

# We should use the "is" operator to explicity compare a value to the built-in types of 
# None, True or False
a is True
b = False
b is False
c = None
c is not None

## and, or, not
a = True
b = True
c = False
print(a and b)
print(a and c)

print (a or c)
print(not a) # The inverse value of a


### Loops and Control Statements
shirt_sizes = ["Small", "Medium", "Large", "X-Large"]
for size in shirt_sizes:
    print(f"The shirt size is {size}")

# Looping over a range of numbers range(start, stop, step)
for num in range(0,4):
    print(f"The number is: {num}")

# We can also step through the range 
for num in range(0, 11, 2):
    print(f"The number in the range: {num}")

# Enumerate allows us to keep track of the index
for index, size in enumerate(shirt_sizes):
    print(f"The shirt size {size} is at index {index}.")

# Looping over a dictionary
hex_colors = {
    "Red": "#FF",
    "Green": "#008",
    "Blue": "#0000FF"
}

# This will loop over just the keys
for color in hex_colors:
    print(f"The value of color is actually: {color}")

# In order to loop over the values, we should use dict.items()
for name, hex_value in hex_colors.items():
    print(f"The color name is: {name} and the hex value is {hex_value}")


# Break and continue only works for the current loop
for color in hex_colors:
    print(f"The first color {color}")
    break

# Return can also be used as a hard-kill switch for a loop
# in a function

def find_first_color():
    for color in hex_colors:
        print(f"The first color in function {color}")
        return

find_first_color()

for color in hex_colors:
    if color != "Green":
        continue
    print(f"The color {color}")


### Exceptions

# Exceptions like anything else in Python are objects, 
# For example, the ZeroDivisionError is a subclass of ArithmeticError
# which is a subclass of Exception

# It's best to catch more specific errors, for example if we know
# we want to catch divide by zero errors then throw ZeroDivisionError
# instead of the more general Exception class

# Exceptions that are allowed to bubble up to the top level of the program
# will cause the program to exit. 

# We can use ctrl-c to exit a running program, which will throw a KeyboardInterrupt
# or use sys.exit() which generates a SystemExit exception. 

# Python has the concept of try/except for code that can potentially throw an
# exception

def catch_value_error_example():
    try:
        x = int(input("Enter a number here: "))
        print(f"The valid number {x}")
    except:
        print("That number was invalid")

# catch_value_error_example()

# Best practice to catch more specific exceptions first 
# and to not catch the general Exception class, especially 
# the BaseException class

def math_exception_example():
    try:
        3.14 / 0
    except ArithmeticError:
        print("We had a general math error: ")
    except ZeroDivisionError:
        print("We had a divide by zero error")

# math_exception_example()

# We can also create our own custom Exception classes

class IncorrectValueError(Exception):
    def __init__(self, value):
        message = f"Got an incorrect value of {value}"
        super().__init__(message)

def raise_incorrect_value_exception():
    my_val = 9999
    if my_val > 100:
        raise IncorrectValueError(my_val)
    
# raise_incorrect_value_exception()

def get_greeting() -> str:
    return "Hello, World!"