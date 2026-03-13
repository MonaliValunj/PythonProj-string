#!/usr/bin/env python3
#Assignment 6 - Palindrome Checker
#Author: Monali Valunj

"""This program checks whether a string entered by the user is a palindrome.
It ignores spaces, punctuation, and case differences.
"""
def filter_string(text):
    """Remove punctuation and spaces and convert to lowercase."""


    return str


def is_palindrome(text):
    """Check palindrome using reversed() function."""
    filtered_str = ""

    # Convert text to lowercase
    text = text.lower()

    # Remove spaces and punctuation
    for char in text:
        if char.isalnum():
            filtered_str += char

    reversed_text = "".join(reversed(filtered_str)) # Reverse the filtered string

    return filtered_str  == reversed_text # Return True if the filtered string is the same as its reverse


def main():
    choice = "y"     # Initialize the choice to 'y' to start the loop


    while choice.lower() == "y":

        user_input = input("Enter a string: ")

        if is_palindrome(user_input):
            print("The string is a palindrome.")
        else:
            print("The string is not a palindrome.")

        choice = input("Do you want to check another string? (y/n): ")

    print("Bye!")


if __name__ == "__main__":
    main()