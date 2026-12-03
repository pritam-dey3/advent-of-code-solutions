def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    lengths = [int(ln) for ln in inp_lines[0].strip().split(",")]

    class CircularList:
        def __init__(self, n) -> None:
            self.arr = list(range(n))
            self.len = n

        def __getitem__(self, key):
            if isinstance(key, int):
                return self.arr[key % self.len]
            elif isinstance(key, slice):
                start = key.start % self.len
                stop = key.stop % self.len
                if start >= stop:
                    return self.arr[start:] + self.arr[:stop]
                else:
                    return self.arr[start:stop]

        def __setitem__(self, key, val):
            if isinstance(key, int):
                self.arr[key % self.len] = val
            elif isinstance(key, slice):
                start = key.start % self.len
                stop = key.stop % self.len
                if start >= stop:
                    self.arr[start:] = val[: self.len - start]
                    self.arr[:stop] = val[self.len - start :]
                else:
                    self.arr[start:stop] = val

    string = CircularList(256)

    cur_pos = 0
    skip_size = 0
    for length in lengths:
        if length != 0:
            sub_arr = string[cur_pos : cur_pos + length]
            string[cur_pos : cur_pos + length] = list(reversed(sub_arr))
        cur_pos += length + skip_size
        skip_size += 1  # noqa: SIM113

    return string[0] * string[1]


def part2(inp: str):
    from functools import reduce
    from operator import xor

    inp_lines = inp.splitlines(keepends=True)

    lengths = [ord(ch) for ch in inp_lines[0].strip()] + [17, 31, 73, 47, 23]

    class CircularList:
        def __init__(self, n) -> None:
            self.arr = list(range(n))
            self.len = n

        def __getitem__(self, key):
            if isinstance(key, int):
                return self.arr[key % self.len]
            elif isinstance(key, slice):
                start = key.start % self.len
                stop = key.stop % self.len
                if start >= stop:
                    return self.arr[start:] + self.arr[:stop]
                else:
                    return self.arr[start:stop]

        def __setitem__(self, key, val):
            if isinstance(key, int):
                self.arr[key % self.len] = val
            elif isinstance(key, slice):
                start = key.start % self.len
                stop = key.stop % self.len
                if start >= stop:
                    self.arr[start:] = val[: self.len - start]
                    self.arr[:stop] = val[self.len - start :]
                else:
                    self.arr[start:stop] = val

    string = CircularList(256)

    cur_pos = 0
    skip_size = 0
    for _ in range(64):
        for length in lengths:
            if length != 0:
                sub_arr = string[cur_pos : cur_pos + length]
                string[cur_pos : cur_pos + length] = list(reversed(sub_arr))
            cur_pos += length + skip_size
            skip_size += 1

    dense_hash = []
    for i in range(0, 256, 16):
        val = reduce(xor, string[i : i + 16])
        dense_hash.append(val)

    hex_hash = ""
    for val in dense_hash:
        hex_hash += format(val, "02x")

    return hex_hash
