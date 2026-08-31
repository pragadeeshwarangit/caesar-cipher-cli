def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            result += char

    return result


def decrypt(text, shift):
    return encrypt(text, -shift)


def brute_force(text):
    print("\n=== Brute Force Results ===")

    for shift in range(26):
        result = decrypt(text, shift)
        print(f"Shift {shift:2}: {result}")


def get_shift():
    while True:
        try:
            return int(input("Enter shift: "))
        except ValueError:
            print("❌ Invalid shift! Please enter a number.")


while True:
    print("\n" + "=" * 35)
    print("       🔐 CAESAR CIPHER CLI")
    print("=" * 35)
    print("1. 🔒 Encrypt")
    print("2. 🔓 Decrypt")
    print("3. 🕵️ Brute Force")
    print("4. 🚪 Exit")

    choice = input("\nChoose an option: ")

    if choice == "1":
        message = input("Enter message: ")

        if not message.strip():
            print("❌ Message cannot be empty!")
            continue

        shift = get_shift()
        result = encrypt(message, shift)

        print("\n🔒 Encrypted:", result)

    elif choice == "2":
        message = input("Enter message: ")

        if not message.strip():
            print("❌ Message cannot be empty!")
            continue

        shift = get_shift()
        result = decrypt(message, shift)

        print("\n🔓 Decrypted:", result)

    elif choice == "3":
        message = input("Enter encrypted message: ")

        if not message.strip():
            print("❌ Message cannot be empty!")
            continue

        brute_force(message)

    elif choice == "4":
        print("\n👋 Goodbye!")
        break

    else:
        print("❌ Invalid option! Please choose 1, 2, 3, or 4.")