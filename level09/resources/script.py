import sys

def reverse_level09_safely(data: bytes) -> str:
    if data and data[-1] == 10:
        data = data[:-1]
    result = ""
    for i in range(len(data)):
        original = data[i] - i
        result += chr(original)
    return result

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Wrong number of arguments\n")
        sys.exit(1)

    with open(sys.argv[1], "rb") as f:
        encrypted = f.read()

    print(reverse_level09_safely(encrypted))
