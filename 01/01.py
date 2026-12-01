import sys
from functools import reduce
from pathlib import Path


def count_numbers(path):
    counts = {}
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line:
            continue
        number = int(line)
        if number in counts:
            counts[number] += 1
        else:
            counts[number] = 1
    return counts

def zero_extreme(counts, extreme, replacement):
    if not counts:
        return None
    key = extreme(counts, key=counts.get)
    value = counts[key]
    counts[key] = replacement
    return (key, value)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(f"Usage: python3 {Path(__file__).name} <file>")
        raise SystemExit(1)
    
    counts = count_numbers(sys.argv[1])
    
    # Part 0
    pairs = [zero_extreme(counts, max, 0) for _ in range(3)]
    print("Part 0 pairs:", pairs)
    total_part_0 = reduce(lambda total, pair: total * pair[0], pairs, 1)
    counts.update(pairs)
    print("Part 0 total:", total_part_0)

    # Part 1
    pairs = [zero_extreme(counts, min, float("inf")) for _ in range(3)]
    print("Part 1 pairs:", pairs)
    total_part_1 = reduce(lambda total, pair: total * pair[0], pairs, 1)
    counts.update(pairs)
    print("Part 1 total:", total_part_1)
