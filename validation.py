def validate_length(length):
    if length < 4:
        print("Password length too short. Setting minimum length to 4.")
        return 4
    return length