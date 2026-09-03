import hashlib
import os


def sha256_file(filename):
    hash_object = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            hash_object.update(data)

    return hash_object.hexdigest()


def sha512_file(filename):
    hash_object = hashlib.sha512()

    with open(filename, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            hash_object.update(data)

    return hash_object.hexdigest()


def compare_hashes(hash1, hash2):
    return hash1 == hash2


def create_original_hash(filename):
    sha256_result = sha256_file(filename)
    sha512_result = sha512_file(filename)

    with open("original_hashes.txt", "w") as hash_file:
        hash_file.write("SHA-256:" + sha256_result + "\n")
        hash_file.write("SHA-512:" + sha512_result + "\n")

    print("\nOriginal hashes created successfully.")

    print("\nSHA-256 Hash:")
    print(sha256_result)

    print("\nSHA-512 Hash:")
    print(sha512_result)


def check_file_integrity(filename):
    if not os.path.exists("original_hashes.txt"):
        print("\nError: No original hash found.")
        print("Please create an original hash first.")
        return

    # Calculate current file hash
    current_hash = sha256_file(filename)

    # Read the original hash
    with open("original_hashes.txt", "r") as hash_file:
        lines = hash_file.readlines()

    original_hash = lines[0].strip().split(":")[1]

    print("\n--- Hash Integrity Check ---")

    print("\nOriginal SHA-256:")
    print(original_hash)

    print("\nCurrent SHA-256:")
    print(current_hash)

    if compare_hashes(original_hash, current_hash):
        print("\nHashes match. Data is unchanged.")
    else:
        print("\nHashes do not match. Data may have been modified.")


print("================================")
print("       FILE HASH CHECKER")
print("================================")

print("\n1. Create original hash")
print("2. Check file integrity")
print("3. Exit")

choice = input("\nEnter your choice: ")

if choice == "1":

    filename = input("\nEnter the file name: ")

    if os.path.exists(filename):
        create_original_hash(filename)
    else:
        print("\nError: File not found.")

elif choice == "2":

    filename = input("\nEnter the file name: ")

    if os.path.exists(filename):
        check_file_integrity(filename)
    else:
        print("\nError: File not found.")

elif choice == "3":

    print("\nExiting program...")

else:

    print("\nInvalid choice.")