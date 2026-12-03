import time


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1

    p2_start = inp_lines.index("Player 2:\n")
    p1_cards = inp_lines[1 : p2_start - 1]
    p2_cards = inp_lines[p2_start + 1 :]

    p1_cards = [int(val.strip()) for val in p1_cards]
    p2_cards = [int(val.strip()) for val in p2_cards]

    while len(p1_cards) != 0 and len(p2_cards) != 0:
        p1_card = p1_cards.pop(0)
        p2_card = p2_cards.pop(0)

        if p1_card > p2_card:
            p1_cards.extend([p1_card, p2_card])
        else:
            p2_cards.extend([p2_card, p1_card])

    winner = p1_cards if len(p1_cards) != 0 else p2_cards
    print(winner)
    score = 0
    for i in range(len(winner), 0, -1):
        score += winner[(len(winner) - i)] * i

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return score


def part2(inp: str):
    pass
