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
    print("3. Exit")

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
        print("Exiting Caesar Cipher...")
        break

    else:
        print("Invalid option. Please choose 1, 2, or 3.")
