
# Python Programming Internship - Task 1
# Maincrafts Technology


# Question 1: Sum of Two Numbers
# Take two numbers from the user and calculate their sum.

print("\n1. SUM OF TWO NUMBERS")

first_number = int(input("Enter the first number: "))
second_number = int(input("Enter the second number: "))

total = first_number + second_number

print("The sum of two numbers is:", total)


# Question 2: Odd or Even Checker
# Check whether the entered number is odd or even.

print("\n2. ODD OR EVEN CHECKER")

number = int(input("Enter a number: "))

if number % 2 == 0:
    print(number, "is an Even number")
else:
    print(number, "is an Odd number")


# Question 3: Factorial Calculation
# Calculate the factorial of a number using a for loop.

print("\n3. FACTORIAL CALCULATION")

number = int(input("Enter a number: "))

factorial = 1

if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, number + 1):
        factorial = factorial * i

    print("The factorial of", number, "is:", factorial)


# Question 4: Fibonacci Sequence
# Generate the Fibonacci sequence for the given number of terms.

print("\n4. FIBONACCI SEQUENCE")

n = int(input("Enter the number of terms: "))

first = 0
second = 1

if n <= 0:
    print("Please enter a positive number")
else:
    print("Fibonacci sequence:")

    for i in range(n):
        print(first, end=" ")

        next_number = first + second
        first = second
        second = next_number

    print()


# Question 5: String Reverse
# Take a string from the user and reverse it.

print("\n5. STRING REVERSE")

text = input("Enter a string: ")

reversed_text = text[::-1]

print("The reversed string is:", reversed_text)


# Question 6: Palindrome Check
# Check whether the entered word is a palindrome or not.

print("\n6. PALINDROME CHECK")

word = input("Enter a word: ")

reversed_word = word[::-1]

if word.lower() == reversed_word.lower():
    print(word, "is a Palindrome")
else:
    print(word, "is not a Palindrome")


# Question 7: Leap Year Check
# Check whether the entered year is a leap year or not.

print("\n7. LEAP YEAR CHECK")

year = int(input("Enter a year: "))

if year % 400 == 0:
    print(year, "is a Leap Year")
elif year % 100 == 0:
    print(year, "is not a Leap Year")
elif year % 4 == 0:
    print(year, "is a Leap Year")
else:
    print(year, "is not a Leap Year")


# Question 8: Armstrong Number
# Check whether the entered number is an Armstrong number or not.

print("\n8. ARMSTRONG NUMBER")

number = int(input("Enter a number: "))

if number < 0:
    print(number, "is not an Armstrong number")
else:
    original_number = number
    number_of_digits = len(str(number))
    total = 0

    while number > 0:
        digit = number % 10
        total = total + digit ** number_of_digits
        number = number // 10

    if original_number == total:
        print(original_number, "is an Armstrong number")
    else:
        print(original_number, "is not an Armstrong number")



