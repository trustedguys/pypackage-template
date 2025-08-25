"""
:author:     Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:maintainer: Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:date:       Monday, 25th August 2025 9:54:16 am
:modified:   Monday, 25th August 2025 9:54:16 am by Krzysztof Pierczyk (krzysztof.pierczyk@gmail.com)
:copyright:  TrustedGuys © 2025
"""

# ============================================================= Imports ============================================================ #

# Standard imports
import argparse

# ================================================================================================================================== #

def main():

    """Entry point for the command line interface (CLI) of the package. This function sets up
    an argument parser and handles command line arguments.

    This is a simple example of a CLI that accepts a single optional argument `--name`.
    If provided, it prints a greeting message with the given name; otherwise, it prints
    a default greeting message.
    """

    # Create the argument parser
    parser = argparse.ArgumentParser(description="A simple CLI for the pypackage_template package.")

    # Add an optional argument
    parser.add_argument('--name', type=str, help='Your name to be greeted')

    # Parse the command line arguments
    args = parser.parse_args()

    # Handle the arguments and print a message
    if args.name:
        print(f"Hello, {args.name}! Welcome to the pypackage_template package.")
    else:
        print("Hello! Welcome to the pypackage_template package.")

# =========================================================== cooler_main ========================================================== #

def cooler_main():

    parser = argparse.ArgumentParser(description="A cooler CLI for the pypackage_template package.")
    parser.add_argument('--name', type=str, help='Your name to be greeted')
    args = parser.parse_args()

    if args.name:
        print(f"Hey there, {args.name}! This is the cooler main function of the pypackage_template package.")
    else:
        print("Hey there! This is the cooler main function of the pypackage_template package.")

# ================================================================================================================================== #
