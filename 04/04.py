import sys
import os

def check_length(string, split_size):
    n = len(string)
    number_splits = (n + split_size - 1) // split_size
    for split_cursor in range(0, split_size):
        letter = "?"
        for split in range(0, number_splits):
            split_cursor_converted = split_cursor + (split_size * split)
            if (split_cursor_converted) >= n or string[split_cursor_converted] == "?":
                continue
            if string[split_cursor_converted] != letter and letter != "?":
                return False
            letter = string[split_cursor_converted]
    return True

def get_min_instructions(string):
    n = len(string)
    for split_size in range(1, n):
        if check_length(string, split_size):
            return split_size
    return n

def solve_first(strings):
    counter = 0
    for string in strings:
        counter += get_min_instructions(string)
    return counter

def solve_second(strings):
    string = ''.join(strings)
    return solve_first([string])

def read_file(arg):
    if os.path.isfile(arg):
        with open(arg, "r") as file:
            strings = [line.strip() for line in file if line.strip()]
    else:
        strings = [arg.strip()]

    return strings

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: python3 {Path(__file__).name} [<file-or-string>]")
        raise SystemExit(1)

    strings = read_file(sys.argv[1])
    #print("First solution:", solve_first(strings))
    print("Second solution:", solve_second(strings))

    
