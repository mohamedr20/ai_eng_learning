
"""Python Excercises For Learning""" 


# 1) Ask for the user's first name and display the output message
# "Hello [First Name]"

def print_first_name() -> None:
    first_name = input("What's your first name? ")
    print(f"Hello {first_name}.")

#print_first_name()


# 2) Ask for the user's first name and then ask for their last name and 
# display the output message: "Hello [First Name] [Last Name]."

def print_full_name() -> None:
    first_name = input("What's your first name? ")
    last_name = input("What's your last name? ")
    print(f"Hello {first_name} {last_name}.")

#print_full_name()

# 3) Write code that will display a joke "What do you call a bear with no teeth?"
# and the next line will display "A gummy bear!"
# try to create it using one line of code.

def tell_bear_joke() -> None:
    print("What do you call a bear with no teeth?", "\nA gummy bear!")  

#tell_bear_joke()

# 4) Ask the user to enter two numbers. Add them together and display the answer
# as "The total is [answer]"

def display_sum() -> None:
    x = int(input("Give the first number "))
    y = int(input("Give the second number "))
    sum = x + y
    print(str(sum))

#display_sum()

# 5) Ask the user to enter three numbers. Add together the first two numbers and then
# multiply this total by the third. Display the answer as "The answer is [total]"

def display_math_total() -> None:
    x = int(input("Give the first number "))
    y = int(input("Give the second number "))
    z = int(input("Give the third number "))
    total = (x + y) * z
    print(str(total))

#display_math_total()

# 6) Ask how many slices of pizza the user started with and ask how many slices they
# have eaten. Work out how many slices they have left and display the answer in a 
# user-friendly format

def show_remaining_pizza_slices() -> None:
    eaten_slices = int(input("How many slices have you eaten? "))
    total_slices = 8 - eaten_slices
    if eaten_slices >= 8:
        print("You've eaten the entire pizza, bro!")
        return
    print(f"You have this many pizza slices left {total_slices}")

show_remaining_pizza_slices()

