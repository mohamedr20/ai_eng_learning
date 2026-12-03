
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

# show_remaining_pizza_slices()

# 7) Ask the user for their name and their age. Add 1 to their age 
# and display the output "[Name] next birthday you will be [new age]"

def print_next_birthday_age() -> None:
    name = input("What is your name? ")
    age = int(input("What is your age? "))
    print(f"{name} next birthday you will be {age + 1}")

# print_next_birthday_age()


# 8) Ask for the total price of the bill, then ask how many diners there are
# Divide the total bill by the number of diners and show how much each 
# person should pay.

def display_diner_payment() -> None:
    total_bill_price = float(input("What is the total bill price? "))
    number_of_diners = int(input("How many diners where there? "))
    single_diner_amount = total_bill_price / number_of_diners
    print(f"The amount owed by each diner if we split evenly is: ${single_diner_amount:.2f}")

 #display_diner_payment()

 # 9) Write a program that will ask for a number of days and then will show 
 # how many hours, minutes and seconds are in that number of days

def display_clock_usage_by_day() -> None:
    number_of_days = int(input("Give me the number of days: "))
    hours_past = 24 * number_of_days
    minutes_past = (hours_past) * 60
    seconds_past = minutes_past * 60
    print(f"Hours: {hours_past}, Minutes: {minutes_past}, Seconds: {seconds_past}")

#display_clock_usage_by_day()

# 10) There are 2,204 pounds in a kilogram. Ask the user to enter a weight of 
# kilograms and convert it to pounds.

def convert_kilograms_to_pounds() -> None:
    kilogram_weight = float(input("Enter in the weight in kg: "))
    pound_weight = kilogram_weight * 2.204
    print(f"Kilogram Weight: {kilogram_weight} Lb Weight: {pound_weight:.2f}")

# convert_kilograms_to_pounds()

# 11) Task the user to enter a number over 100 and then enter a number under 10
# and tell them how many times the smaller number goes into the larger number
# in a user-friendly format

def prints_how_many_times_number_fits() -> None:
    large_number = int(input("Enter a number larger than 100: "))
    small_number = int(input("Enter a number smaller than 10: "))
    if large_number < 100:
        print("Number has to be larger than 100! ")
        return
    print(f"The small number goes into the large number, this many times {large_number // small_number}")

#prints_how_many_times_number_fits()

### Loop Excercises 

# 35) Ask the user to enter their name and then display the name three times
def print_name_three_times() -> None: 
    name = input("What's your name? ")
    for _ in range(3):
        print(name)

# print_name_three_times()

# 42) Set a variable called total to 0. Ask the user to enter 5 numbers, and 
# after each input ask them if they want that number included. If they do, then 
# add the number to the total. If they do not want it included, don't add it to
# the total. After they have entered all five numbers, display the total.

def find_total_for_five_numbers() -> None:
    total = 0
    for _ in range(5):
        num = int(input("Enter in the number here: "))
        is_included = bool(input("Is this number included? "))
        if is_included:
            total += num
    print(f"The final total: {total}")

# find_total_for_five_numbers()

