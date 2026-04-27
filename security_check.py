def check_password_strength(password):
    if len(password) >= 12:
        print("Password Strength: Very Strong")
    elif len(password) >= 8:
        print("Password Strength: Strong")
    else:
        print("Password Strength: Moderate")