# Event-Driven Loop (User Input)
# A common pattern uses a while True loop to keep asking for user input until a specific 
# keyword is entered.

while True:
    user_input = input("Type 'exit' to quit: ")
    if user_input.lower() == "exit":
        print("Goodbye!")
        break
    print(f"You entered: {user_input}")