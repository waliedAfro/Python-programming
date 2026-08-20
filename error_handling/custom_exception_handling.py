"""
Creating Custom Exception Classes
For domain-specific error handling in larger projects, inherit from Python's built-in Exception class.
"""

class InsufficientFundsError(Exception):
    """Raised when an account balance is too low for a transaction."""
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(f"Attempted to spend ${amount}, but balance is only ${balance}.")

def withdraw(balance, amount):
    if amount > balance:
        raise InsufficientFundsError(balance, amount)
    return balance - amount

try:
    new_balance = withdraw(50, 100)
except InsufficientFundsError as err:
    print(err)