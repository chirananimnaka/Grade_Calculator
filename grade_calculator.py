"""
Grade Calculator Script
-----------------------
This script calculates the average and grade for students based on 3 subject marks.
It runs in a continuous loop until the user types 'Exit'.
"""

def main():
    while True:
        # --- Section 1: Input Collection ---
        print("\n" + "-"*33)
        name = input("Enter Student Name (type 'Exit' to quit): ").strip()
        
        # Check termination condition
        if name.lower() == 'exit':
            print("Exiting the program. Goodbye!")
            break

        try:
            # Taking 3 subject marks
            mark1 = float(input("Enter Mark for Subject 1: "))
            mark2 = float(input("Enter Mark for Subject 2: "))
            mark3 = float(input("Enter Mark for Subject 3: "))
        except ValueError:
            # Handle non-numeric inputs
            print("Invalid input! Please enter numeric values for marks.")
            continue

        # --- Section 2: Calculation Logic ---
        # Calculate the average
        average = (mark1 + mark2 + mark3) / 3
        
        # Determine the Grade based on thresholds
        if average >= 75:
            grade = "Grade A"
        elif average >= 60:
            grade = "Grade B"
        elif average >= 40:
            grade = "Grade C"
        else:
            grade = "Fail"

        # --- Section 3: Clean Formatted Output ---
        print("-" * 33)
        print(f"Name   : {name}")
        print(f"Average: {average:.1f}")
        print(f"Grade  : {grade}")
        print("-" * 33)

if __name__ == "__main__":
    main()
