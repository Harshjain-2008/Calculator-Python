"""
calculator using python basic concepts:
# Variables & Data Types
# If-Else Conditions
# Functions
# Loops
# Lists
# File Handling

{Harshcorex}
"""

def calculator():

    valid_operators = ["+","-","*","/"]

    while True:

        num1 = float(input("enter your number: "))
        operators = input("Enter your operator(+,-,*,/): ")
        if operators not in  valid_operators:
            print("Invalid operator")
            continue

        num2 = float(input("Enter your 2nd number: "))

        if operators == "+":
            result = num1 + num2
        elif operators == "-":
            result = num1 - num2
        elif operators == "*":
            result = num1 * num2
        elif operators == "/":

            if num2 == 0:
                print("INvalid as can't devide with zero")
                continue
            else:
                result = num1 / num2

        print(f"\nResult: {num1} {operators} {num2} = {result}\n")


calculator()



