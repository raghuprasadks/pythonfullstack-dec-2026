# ATM Withdrawal Simulation
# Problem Statement:

# Write a Python program to simulate a simple ATM withdrawal system.

# Conditions:

# Take account balance and withdrawal amount as input.

# Check:

# If the withdrawal amount is greater than balance, print "Insufficient balance".

# If the withdrawal amount is not a multiple of 100, print "Enter amount in multiples of 100".

# Otherwise, deduct the withdrawal amount and print the new balance.

# Assume a ₹10 transaction charge applies for every successful withdrawal.


# balance = float(input("Enter account balance: "))
# amount = float(input("Enter withdrawal amount: "))

# # Condition 1: Check if amount exceeds balance
# if amount > balance:
#     print("Insufficient balance!")

# # Condition 2: Check if amount is multiple of 100
# elif amount % 100 != 0:
#     print("Enter amount in multiples of 100!")

# # Condition 3: Successful transaction
# else:
#     service_charge = 10
#     balance = balance - amount - service_charge
#     print("Transaction successful!")
#     print(f"₹{service_charge} service charge applied.")
#     print(f"Remaining balance: ₹{balance}")

#2)Count uppercase, lowercase, digits, and special characters without built in functions


# text = input("Enter a string: ")

# upper = lower = digit = special = 0

# for ch in text:
#     if 'A' <= ch <= 'Z':      # Uppercase letters
#         upper += 1
#     elif 'a' <= ch <= 'z':    # Lowercase letters
#         lower += 1
#     elif '0' <= ch <= '9':    # Digits
#         digit += 1
#     else:
#         special += 1          # Everything else

# print("Uppercase:", upper)
# print("Lowercase:", lower)
# print("Digits:", digit)
# print("Special characters:", special)

