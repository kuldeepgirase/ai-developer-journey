class Customer:

    @staticmethod
    def is_valid_email(email):
        # Check if the email contains '@' and '.'
        if '@' in email and '.' in email:
            return True
        else:
            return False

# Call the static method to check if an email is valid
print(Customer.is_valid_email("kuldeep@gmail.com"))  # Output: True
print(Customer.is_valid_email("invalid-email"))     # Output: False