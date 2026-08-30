def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')

            shifted = (ord(char) - start + shift) % 26

            result += chr(start + shifted)
        else:
            result += char

    return result

def decrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')

            shifted = (ord(char) - start - shift) % 26

            result += chr(start + shifted)
        else:
            result += char

    return result

while True:
    print("\n================================")
    print("       CAESAR CIPHER")
    print("================================")
    print("1. Encrypt")
    print("2. Decrypt")
    print("3. Brute Force Caesar Cipher")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        message = input("Enter your message: ")
        try:
            shift = int(input("Enter shift value: "))
        except ValueError:
            print("Invalid shift. Please enter a number.")
            continue

        encrypted = encrypt(message, shift)
        print("Encrypted message:", encrypted)

    elif choice == "2":
        message = input("Enter your message: ")
        try:
            shift = int(input("Enter shift value: "))
        except ValueError:
            print("Invalid shift. Please enter a number.")
            continue

        decrypted = decrypt(message, shift)
        print("Decrypted message:", decrypted)

    elif choice == "3":
        message = input("Enter encrypted message: ")

        print("\nPossible decryptions:")
        print("-" * 40)

        for shift in range(26):
            decrypted = decrypt(message, shift)
            print(f"Shift {shift:2}: {decrypted}")

    elif choice == "4":
        print("Exiting Caesar Cipher...")
        break

    else:
        print("Invalid option. Please choose 1, 2, 3, or 4.")