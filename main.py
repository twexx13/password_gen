from user_input import get_user_preferences
from validation import validate_length
from character_setup import setup_characters
from password_builder import build_password
from security_check import check_password_strength


def main():
    print("=== Strong Password Generator ===")

    length, use_uppercase, use_numbers, use_symbols = get_user_preferences()

    length = validate_length(length)

    characters, password = setup_characters(
        use_uppercase,
        use_numbers,
        use_symbols
    )

    final_password = build_password(length, characters, password)

    print("\nGenerated Strong Password:", final_password)

    check_password_strength(final_password)


if __name__ == "__main__":
    main()