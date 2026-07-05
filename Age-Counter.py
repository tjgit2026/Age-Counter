try:
    # 1. Ask the user for their age input
    user_input = input("Enter your age: ")
    
    # 2. Check if the value can be converted into a whole integer. 
    # If it is a decimal (e.g., 12.5) or text (e.g., "abc"), it triggers a ValueError.
    age = int(user_input)
    
    # 3. If it is a valid integer, check if it's odd or even
    if age % 2 == 0:
        print("The entered age is Even.")
    else:
        print("The entered age is Odd.")

except ValueError:
    # 4. Handle any letters, decimals, or special characters safely
    print("ValueError: Invalid input! Age must be a whole integer number.")
