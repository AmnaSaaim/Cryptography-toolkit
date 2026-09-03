from cryptography.fernet import Fernet
import os


def generate_key():
    key = Fernet.generate_key()

    with open("secret.key", "wb") as key_file:
        key_file.write(key)

    print("Encryption key generated successfully.")

    print("Key saved at:", os.path.abspath("secret.key"))


def load_key():
    if not os.path.exists("secret.key"):
        print("Error: secret.key not found.")
        print("Generate a key first.")
        return None

    with open("secret.key", "rb") as key_file:
        return key_file.read()


def encrypt_file(filename):
    key = load_key()

    if key is None:
        return

    try:
        with open(filename, "rb") as file:
            data = file.read()

        fernet = Fernet(key)
        encrypted_data = fernet.encrypt(data)

        encrypted_filename = filename + ".encrypted"

        with open(encrypted_filename, "wb") as file:
            file.write(encrypted_data)

        print("File encrypted successfully.")
        print("Encrypted file:", encrypted_filename)

    except FileNotFoundError:
        print("Error: File not found.")


def decrypt_file(filename):
    key = load_key()

    if key is None:
        return

    try:
        with open(filename, "rb") as file:
            encrypted_data = file.read()

        fernet = Fernet(key)
        decrypted_data = fernet.decrypt(encrypted_data)

        if filename.endswith(".encrypted"):
            decrypted_filename = filename[:-10]
        else:
            decrypted_filename = filename + ".decrypted"

        with open(decrypted_filename, "wb") as file:
            file.write(decrypted_data)

        print("File decrypted successfully.")
        print("Decrypted file:", decrypted_filename)

    except FileNotFoundError:
        print("Error: File not found.")
    except Exception:
        print("Error: Decryption failed.")
        print("The file may be corrupted or the wrong key may have been used.")


print("================================")
print("       FILE CRYPTO TOOL")
print("================================")

print("\n1. Generate encryption key")
print("2. Encrypt file")
print("3. Decrypt file")
print("4. Exit")

choice = input("\nEnter your choice: ")

if choice == "1":
    generate_key()

elif choice == "2":
    filename = input("Enter the file name to encrypt: ")
    encrypt_file(filename)

elif choice == "3":
    filename = input("Enter the encrypted file name: ")
    decrypt_file(filename)

elif choice == "4":
    print("Exiting...")

else:
    print("Invalid choice.")