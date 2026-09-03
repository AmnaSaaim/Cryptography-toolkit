def encrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('A')
            shifted = (ord(char) - start + shift) % 26
            result += chr(start + shifted)
            key_index += 1
        else:
            result += char

    return result


def decrypt(text, key):
    result = ""
    key = key.upper()
    key_index = 0

    for char in text:
        if char.isalpha():
            start = ord('A') if char.isupper() else ord('a')
            shift = ord(key[key_index % len(key)]) - ord('A')
            shifted = (ord(char) - start - shift) % 26
            result += chr(start + shifted)
            key_index += 1
        else:
            result += char

    return result


if __name__ == "__main__":
    message = input("Enter your message: ")
    key = input("Enter key: ")

    encrypted = encrypt(message, key)
    decrypted = decrypt(encrypted, key)

    print("Encrypted message:", encrypted)
    print("Decrypted message:", decrypted)