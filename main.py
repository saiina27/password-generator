import random
import string
import argparse

def generate_password(length=12, use_uppercase=True, use_lowercase=True, use_digits=True, use_special=True):
    """
    Generate a random password with specified characteristics.

    Args:
        length (int): Length of the password
        use_uppercase (bool): Include uppercase letters
        use_lowercase (bool): Include lowercase letters
        use_digits (bool): Include digits
        use_special (bool): Include special characters

    Returns:
        str: Generated password
    """
    # Build the character pool
    chars = ''
    if use_lowercase:
        chars += string.ascii_lowercase
    if use_uppercase:
        chars += string.ascii_uppercase
    if use_digits:
        chars += string.digits
    if use_special:
        chars += string.punctuation

    if not chars:
        raise ValueError("At least one character type must be selected")

    # Generate password
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def main():
    parser = argparse.ArgumentParser(description='Generate a random password')
    parser.add_argument('-l', '--length', type=int, default=12,
                        help='Length of the password (default: 12)')
    parser.add_argument('--no-uppercase', action='store_true',
                        help='Exclude uppercase letters')
    parser.add_argument('--no-lowercase', action='store_true',
                        help='Exclude lowercase letters')
    parser.add_argument('--no-digits', action='store_true',
                        help='Exclude digits')
    parser.add_argument('--no-special', action='store_true',
                        help='Exclude special characters')

    args = parser.parse_args()

    # Determine which character types to use
    use_uppercase = not args.no_uppercase
    use_lowercase = not args.no_lowercase
    use_digits = not args.no_digits
    use_special = not args.no_special

    try:
        password = generate_password(
            length=args.length,
            use_uppercase=use_uppercase,
            use_lowercase=use_lowercase,
            use_digits=use_digits,
            use_special=use_special
        )
        print(f"Generated password: {password}")
    except ValueError as e:
        print(f"Error: {e}")
        return 1

    return 0

if __name__ == '__main__':
    exit(main())