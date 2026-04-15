import sys


def load_font(filename):
    with open(filename) as f:
        lines = f.read().splitlines()

    letters = []
    i = 0

    while i < len(lines):
        letter = lines[i:i + 8]
        letters.append(letter)
        i += 9

    return letters


def print_text(text, letters):
    parts = text.split("\n")

    output = []

    for part in parts:
        for row in range(8):
            line = ""
            for char in part:
                index = ord(char) - 32
                if 0 <= index < len(letters):
                    line += letters[index][row]
            output.append(line)

    return output


def main():
    if len(sys.argv) < 2:
        print("Usage: ascii_art <text> [font]")
        return

    text = sys.argv[1]
    font_file = "standard.txt"

    if len(sys.argv) == 3:
        font_file = sys.argv[2]

    letters = load_font(font_file)
    result = print_text(text, letters)

    for line in result:
        print(line)


if __name__ == "__main__":
    main()