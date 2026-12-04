from itertools import cycle, product

# barcode_scores = {}


def min_instruction(barcode: str):
    unique_chars = set(barcode)
    unique_chars.discard("?")
    # print(unique_chars)
    if len(unique_chars) <= 1:
        return 1

    # orig_barcode = barcode
    # while barcode[-1] == "?":
    #     barcode = barcode[:-1]

    for instr_size in range(1, len(barcode) + 1):
        instr_found = False
        for perm in product(unique_chars, repeat=instr_size):
            if len(set(perm)) < len(unique_chars):
                continue
            # print("".join(perm))
            instr_found = True
            instr = cycle(perm)
            for col in barcode:
                next_instr = next(instr)
                if col == "?":
                    continue
                if col != next_instr:
                    instr_found = False
                    break
            if instr_found:
                # print("\n" + "".join(perm))
                break
        if instr_found:
            break

    # barcode_scores[orig_barcode] = instr_size

    return instr_size


def part1(inp: str):
    total = 0
    for barcode in inp.splitlines():
        total += min_instruction(barcode)
        # print(f"{barcode} => {total}")

    # with open("2026/4/with_stripping.json", "w+") as f:
    #     json.dump(barcode_scores, f)

    return total


def merge(prev_instr: str, new_chunk: str):
    new_instr = prev_instr
    for i, col in enumerate(prev_instr):
        if i >= len(new_chunk):
            return new_instr
        if col == "?":
            new_instr = new_instr[:i] + new_chunk[i] + new_instr[i + 1 :]
        elif new_chunk[i] == "?":
            continue
        elif col != new_chunk[i]:
            # print(col, i, end="\t")
            return
    return new_instr


def part2(inp: str):
    barcode = inp.replace("\n", "")

    for instr_size in range(1, len(barcode) + 1):
        instr_found = True
        probable_instr = barcode[:instr_size]

        for i in range(len(barcode) // instr_size + 1):
            # print(instr_size, probable_instr, barcode[instr_size * i: instr_size * (i + 1)])
            probable_instr = merge(
                probable_instr, barcode[instr_size * i: instr_size * (i + 1)]
            )
            # print(probable_instr, "\n")
            if probable_instr is None:
                instr_found = False
                break

        if instr_found:
            break

    return instr_size
