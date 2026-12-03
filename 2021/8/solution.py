import time

import numpy as np


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1

    def parse_display(display: str):
        signals, output = display.strip().split(" | ")
        signals = signals.split(" ")
        output = output.split(" ")
        return signals, output

    displays = [parse_display(disp) for disp in inp_lines]
    # print(displays)

    total_occ = 0
    for signals, output in displays:
        output_lens = np.array([len(digit) for digit in output])
        total_occ += np.isin(output_lens, [2, 4, 3, 7]).sum()
        # print(total_occ)

    print(total_occ)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return total_occ


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1

    def parse_display(display: str):
        signals, output = display.strip().split(" | ")
        signals = signals.split(" ")
        output = output.split(" ")
        return signals, output

    def get_clean_output(signals: list[str], outputs: list[str]) -> int:
        mapping: dict[str, int] = {}
        signal_1 = ""
        signal_4: str = ""
        signals_len5: list[frozenset[str]] = []
        signals_len6: list[frozenset[str]] = []
        for signal in signals:
            match len(signal):
                case 2:
                    mapping[frozenset(signal)] = 1
                    signal_1 = signal
                case 3:
                    mapping[frozenset(signal)] = 7
                case 4:
                    mapping[frozenset(signal)] = 4
                    signal_4 = signal
                case 7:
                    mapping[frozenset(signal)] = 8
                case 5:
                    signals_len5.append(frozenset(signal))
                case 6:
                    signals_len6.append(frozenset(signal))

        for signal in signals_len5:
            if len(signal.intersection(signal_1)) == 2:
                mapping[signal] = 3
                signals_len5.remove(signal)

        for signal in signals_len5:
            if len(signal.intersection(signal_4)) == 3:
                mapping[signal] = 5
                signals_len5.remove(signal)

        mapping[signals_len5[0]] = 2

        for signal in signals_len6:
            if len(signal.intersection(signal_1)) != 2:
                mapping[signal] = 6
                signals_len6.remove(signal)

        for signal in signals_len6:
            if len(signal.intersection(signal_4)) == 4:
                mapping[signal] = 9
                signals_len6.remove(signal)

        mapping[signals_len6[0]] = 0

        res: int = 0
        for i, out in enumerate(outputs):
            res += mapping[frozenset(out)] * (10 ** (3 - i))

        return res

    displays = [parse_display(disp) for disp in inp_lines]
    # print(displays)

    total_sum = 0
    for signals, output in displays:
        res = get_clean_output(signals, output)
        total_sum += res
        # print(res)

    print(total_sum)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return total_sum
