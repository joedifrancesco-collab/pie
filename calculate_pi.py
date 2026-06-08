"""
Pi Calculator - Calculates pi to arbitrary decimal places
Uses the mpmath library for arbitrary precision arithmetic
"""

import time
import sys

try:
    from mpmath import mp
except ImportError:
    print("Error: mpmath is not installed.")
    print("Install it with: pip install mpmath")
    sys.exit(1)


def display_menu():
    """Display the menu options for precision levels."""
    print("\n" + "="*60)
    print("PI CALCULATOR - Arbitrary Precision")
    print("="*60)
    print("\nSelect the number of decimal places for pi calculation:")
    print("  1. 1,000 decimal places")
    print("  2. 10,000 decimal places")
    print("  3. 100,000 decimal places")
    print("  4. 1,000,000 decimal places")
    print("  5. 5,000,000 decimal places")
    print("\n" + "-"*60)


def get_user_choice():
    """Get valid user input for precision level."""
    while True:
        try:
            choice = input("Enter your choice (1-5): ").strip()
            if choice in ["1", "2", "3", "4", "5"]:
                return int(choice)
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
        except KeyboardInterrupt:
            print("\n\nProgram cancelled by user.")
            sys.exit(0)
        except Exception as e:
            print(f"Error: {e}")


def get_decimal_places(choice):
    """Map user choice to number of decimal places."""
    choices = {
        1: 1000,
        2: 10000,
        3: 100000,
        4: 1000000,
        5: 5000000
    }
    return choices[choice]


def calculate_and_display_pi(decimal_places):
    """Calculate pi and display it."""
    print(f"\nCalculating pi to {decimal_places:,} decimal places...")
    print("-"*60)
    
    start_time = time.perf_counter()
    
    # Set precision: add extra digits for calculation accuracy
    # mp.dps (decimal places) needs to be higher than output precision
    mp.dps = decimal_places + 50
    
    # Calculate pi
    pi_value = mp.pi
    
    # Convert to string and format
    pi_str = mp.nstr(pi_value, decimal_places + 1, strip_zeros=False)
    
    end_time = time.perf_counter()
    elapsed_time = end_time - start_time
    
    print(f"\nCalculation completed in {elapsed_time:.4f} seconds")
    print(f"\nPi to {decimal_places:,} decimal places:\n")
    
    # Display pi with better formatting
    if len(pi_str) > 80:
        # Display first 80 chars, then wrap
        print(pi_str[:80])
        remaining = pi_str[80:]
        while remaining:
            print(remaining[:80])
            remaining = remaining[80:]
    else:
        print(pi_str)
    
    print("\n" + "="*60)
    print(f"Total digits displayed: {len(pi_str)} (including decimal point)")
    # Format time display with at least 2 decimal places
    if elapsed_time < 0.01:
        time_str = f"{elapsed_time:.6f}"
    elif elapsed_time < 1:
        time_str = f"{elapsed_time:.4f}"
    else:
        time_str = f"{elapsed_time:.2f}"
    print(f"Computation time: {time_str} seconds")
    print("="*60)


def main():
    """Main program loop."""
    try:
        display_menu()
        choice = get_user_choice()
        decimal_places = get_decimal_places(choice)
        calculate_and_display_pi(decimal_places)
    except KeyboardInterrupt:
        print("\n\nProgram cancelled by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
