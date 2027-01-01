# Problem: Input Validation
# Check if the input is a valid integer from -100 to 100.
#
# Approach (my version):
# Convert input to an integer using try-except.
# Check whether it lies within the given range.
# Print Invalid if conversion fails.
#
# Time: O(n), where n is the input length.
# Space: O(n) for storing the input string.
#
# Better idea:
# Use strict string validation if spaces or
# additional symbols must be rejected.

n = input()

try:
    num = int(n)

    if -100 <= num <= 100:
        print("Valid")
    else:
        print("Invalid")

except ValueError:
    print("Invalid")
