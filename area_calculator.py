# READ THIS BEFORE RUNNING THIS CODE
# Make sure you have "prompt_toolkit" installed
# To install it do "pip install prompt_toolkit"

import math as m
from prompt_toolkit import prompt

RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
ORANGE = "\033[38;5;208m"
INDIGO = "\033[38;5;63m"
VIOLET = "\033[38;5;129m"
BOLD = "\033[1m"
RESET = "\033[0m"

invalid_input = "Invalid input. Please enter a positive number."

def is_valid_option(num, error):
    try:
        val = int(num)
        if val < 1 or val > 7:
            print(f"{RED}{error}{RESET}")
            return False
        return True
    except ValueError:
        print(f"{RED}{error}{RESET}")
        return False

def get_dimension(placeholder_text):
    while True:
        val = prompt("> ", placeholder=placeholder_text)
        try:
            num = float(val)
            if num <= 0:
                print(f"{RED}{invalid_input}{RESET}")
                continue
            return num
        except ValueError:
            print(f"{RED}{invalid_input}{RESET}")

def goodbye():
    print(f"{YELLOW}Goodbye!{RESET}")
    exit()

while True:
    print(
        f"""\n{BOLD}{CYAN}=== Welcome to my improved area calculator ==={RESET}
Choose a shape to calculate the area:

    {RED}1. Circle{RESET}
    {ORANGE}2. Square{RESET}
    {YELLOW}3. Rectangle{RESET}
    {GREEN}4. Triangle{RESET}
    {CYAN}5. Parallelogram{RESET}
    {INDIGO}6. Trapezoid{RESET}
    {VIOLET}7. Exit{RESET}
    """
    )

    _input = prompt("> ", placeholder="Enter a number (1-7)")
    if not is_valid_option(_input, "Invalid option. Please enter a number between 1 and 7."):
        continue

    choice = int(_input)

    match choice:
        case 1:
            r = get_dimension("Enter radius")
            area = m.pi * (r ** 2)
            print(f"{GREEN}Area of Circle: {area:.2f}{RESET}")

        case 2:
            s = get_dimension("Enter side length")
            area = s ** 2
            print(f"{GREEN}Area of Square: {area:.2f}{RESET}")

        case 3:
            l = get_dimension("Enter length")
            w = get_dimension("Enter width")
            area = l * w
            print(f"{GREEN}Area of Rectangle: {area:.2f}{RESET}")

        case 4:
            b = get_dimension("Enter base")
            h = get_dimension("Enter height")
            area = 0.5 * b * h
            print(f"{GREEN}Area of Triangle: {area:.2f}{RESET}")

        case 5:
            b = get_dimension("Enter base")
            h = get_dimension("Enter height")
            area = b * h
            print(f"{GREEN}Area of Parallelogram: {area:.2f}{RESET}")

        case 6:
            a = get_dimension("Enter top base (a)")
            b = get_dimension("Enter bottom base (b)")
            h = get_dimension("Enter height")
            area = 0.5 * (a + b) * h
            print(f"{GREEN}Area of Trapezoid: {area:.2f}{RESET}")

        case 7:
            goodbye()

    again = prompt("> ", placeholder="Calculate again? (y/n)")
    if again.lower() != 'y':
        goodbye()
