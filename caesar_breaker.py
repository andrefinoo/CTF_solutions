def encrypt(text: str, key: int) -> str:
    result = ""

    for char in text:
        if "a" <= char <= "z":
            offset = ord("a")
            result += chr((ord(char) - offset + key) % 26 + offset)
        elif "A" <= char <= "Z":
            offset = ord("A")
            result += chr((ord(char) - offset + key) % 26 + offset)
        else:
            result += char

    return result


def brute_force(ciphertext: str) -> list[tuple[int, str]]:
    results = []

    for key in range(26):
        decrypted_text = encrypt(ciphertext, key)
        results.append((key, decrypted_text))

    return results


def main() -> None:
    print("=== ATTACCO BRUTE FORCE AL CIFRARIO DI CESARE ===")
    print()

    ciphertext = input("Inserisci il testo cifrato: ")
    print()
    print("Provando tutte le chiavi possibili...")
    print()

    results = brute_force(ciphertext)

    for key, text in results:
        print(f"Chiave {key:2d}: {text}")


if __name__ == "__main__":
    main()