def check_char(char):
    """Check if a character is a number or letter."""
    if char.isdigit():
        return "number"
    elif char.isalpha():
        return "letter"
    else:
        return "neither"


# Test the function
if __name__ == "__main__":
    print(check_char('5'))      # Output: number
    print(check_char('a'))      # Output: letter
    print(check_char('Z'))      # Output: letter
    print(check_char('@'))      # Output: neither
