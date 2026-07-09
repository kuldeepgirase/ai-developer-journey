amount = int(input("Enter Amount: "))

# Raises an exception if the amount exceeds the daily withdrawal limit.
if amount >= 70000:
    raise ValueError("Withdrawal limit exceeded.")

# Executes only if no exception raised.
print("Withdrawal Successful.")