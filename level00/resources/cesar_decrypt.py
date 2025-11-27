import sys

def cesar_decrypt(text):
    decrypted_text = ""
    for shift_try in range(1, 26):
        decrypted = ""
        for char in text:
            decrypted_char = chr((ord(char) - ord('a') - shift_try) % 26 + ord('a'))
            decrypted += decrypted_char
        decrypted_text += f"Shift {shift_try}: {decrypted}\n"
    return decrypted_text

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Wrong number of arguments.")
        sys.exit(1)
    
    result = cesar_decrypt(sys.argv[1])
    print(result)