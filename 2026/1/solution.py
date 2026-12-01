from collections import defaultdict


def sort_ids(inp: str):
    counts: dict[str, int] = defaultdict(int)
    for num in inp.splitlines():
        if not num:
            continue
        if num not in counts:
            counts[num] = 0
        else:
            counts[num] += 1

    return sorted(counts.keys(), key=lambda k: counts[k], reverse=True)


def part1(inp: str):
    sorted_ids = sort_ids(inp)
    print("Top 3:", sorted_ids[:3])
    return int(sorted_ids[0]) * int(sorted_ids[1]) * int(sorted_ids[2])


def part2(inp: str):
    sorted_ids = sort_ids(inp)
    print("Bottom 3: ", sorted_ids[-3:])
    return int(sorted_ids[-1]) * int(sorted_ids[-2]) * int(sorted_ids[-3])
