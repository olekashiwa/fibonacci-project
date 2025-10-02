def is_password_valid(password):
    return len(password) > 6

# Пример:
print(is_password_valid("12345"))      # False
print(is_password_valid("1234567"))    # True