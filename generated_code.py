Here is an example of how you can add a function to validate email addresses in Python:
```
import re

def validate_email(email):
    """
    Validate an email address using a regular expression.
    Returns True if the email is valid, False otherwise.
    """
    email_regex = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    if re.match(email_regex, email):
        return True
    else:
        return False

# Example usage:
email = "example@example.com"
if validate_email(email):
    print(f"{email} is a valid email address")
else:
    print(f"{email} is not a valid email address")

email = "invalid email"  # missing @ or domain name
if validate_email(email):
    print(f"{email} is a valid email address")  # should not print this
else:
    print(f"{email} is not a valid email address")
```
This code uses the `re` (regular expressions) module to define a regular expression pattern that matches most common email addresses. The pattern checks for:

* One or more characters (letters, numbers, dots, underscores, percent signs, plus signs) before the `@` symbol.
* An `@` symbol followed by:
	+ One or more characters (letters, numbers, dots, hyphens) that are not dots or hyphens.
	+ A dot (`.`) followed by:
		- Two or more letters (case-insensitive).

The `validate_email` function takes an email address as input and returns `True` if the email matches the pattern, and `False` otherwise.

Note that this is a simple validation and may not catch all possible invalid email addresses. You can adjust the regular expression pattern to be more or less strict depending on your specific needs.