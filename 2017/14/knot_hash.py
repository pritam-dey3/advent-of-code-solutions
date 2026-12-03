from functools import reduce
from operator import xor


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


def knot_hash(string: str):
    lengths = [ord(ch) for ch in string] + [17, 31, 73, 47, 23]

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

    bin_hash = ""
    for val in dense_hash:
        hex_hash = format(val, "02x")
        for c in hex_hash:
            bin_hash += bin(int(c, 16))[2:].zfill(4)

    return bin_hash
