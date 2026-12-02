import sys
from pathlib import Path

VALUES = [6, 1, 2, 3, 4, 5]
ROTATION = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5,
}


def get_distance(character, dest):
    dest_index = ROTATION[dest]
    diff = dest_index - ROTATION[character]
    return VALUES[diff if diff >= 0 else diff + 6]

def read_letters(path):
    with Path(path).open() as file:
        letters = file.read().strip()
    return letters


def solve_one(letters):
    counter = 0
    cursor = "r"
    for letter in letters:
        increment = get_distance(cursor, letter)
        counter += increment
        cursor = letter
    return counter

def count_letters(letters):
    counter = {}
    for letter in letters:
        counter[letter] = counter.get(letter, 0) + 1
    return counter

def solve_two(letters):
    counter = count_letters(letters)
    cursor = "r"
    total = 0
    for key in "rvbgyo":
        if key == "r":
            total += counter[key] * 6
        elif key in counter:
            total += (counter[key] - 1) * 6 + get_distance(cursor, key)
            cursor = key
    return total

def get_letters(argument):
    path = Path(argument)
    if path.is_file():
        return read_letters(path)
    return argument.strip()


if __name__ == "__main__":
    if len(sys.argv) > 2:
        print(f"Usage: python3 {Path(__file__).name} [<file-or-string>]")
        raise SystemExit(1)

    if len(sys.argv) == 2:
        letters = get_letters(sys.argv[1])
    else:
        letters = input("String: ").strip()

    print("Answer 0:", solve_one(letters))
    print("Answer 1", solve_two(letters))
