#!/usr/bin/env python3
"""
A simple Python program that checks if a name is 'Cesar' and responds accordingly.
"""

def main():
    # Ask the user for their name
    name = input("What is your name? ")
    
    # Check if the name is "Cesar" (case-sensitive)
    if name == "Cesar":
        print("Beautiful Name")
    else:
        print("Change it!!")

if __name__ == "__main__":
    main()