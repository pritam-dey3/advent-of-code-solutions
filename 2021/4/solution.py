from __future__ import annotations

import time

import numpy as np


def part1(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()

    # solution part-1

    class Board:
        def __init__(self, name, lines) -> None:
            self.name = name
            self.board = np.array([
                [int(val) for val in line.strip().split()] for line in lines
            ])
            self.marks = np.zeros((5, 5))
            self.rank = -1
            self.winning_draw = -1

        def play(self, draw: int) -> Board | None:
            # if it has won already put it aside
            if self.rank != -1:
                return None
            self.marks[np.where(self.board == draw)] = 1
            row_sum = self.marks.sum(axis=0)
            col_sum = self.marks.sum(axis=1)
            if (np.any(row_sum == 5)) or (np.any(col_sum == 5)):
                self.winning_draw = draw
                return self
            return None

        def show(self, mark=False):
            print(f"Board-{self.name}")
            for i in range(self.board.shape[0]):
                if mark:
                    print(self.marks[i, :])
                else:
                    print(self.board[i, :])

    draws = [int(val) for val in inp_lines[0].strip().split(",")]
    boards: list[Board] = []

    for i in range(2, len(inp_lines), 6):
        boards.append(Board(i - 1, inp_lines[i : i + 5]))

    # play game
    winner = None
    rank = 1
    for draw in draws:
        for board in boards:
            winner = board.play(draw)
            if winner:
                board.rank = rank
                rank += 1
                break
        if winner:
            break

    winner_sum = winner.board[np.where(winner.marks != 1)].sum()

    winner.show()
    print(winner.winning_draw)
    print(winner_sum)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return winner_sum * winner.winning_draw


def part2(inp: str):
    inp_lines = inp.splitlines(keepends=True)

    start_time = time.time()
    # solution part-1

    class Board:
        def __init__(self, name, lines) -> None:
            self.name = name
            self.board = np.array([
                [int(val) for val in line.strip().split()] for line in lines
            ])
            self.marks = np.zeros((5, 5))
            self.rank = -1
            self.winning_draw = -1

        def play(self, draw: int) -> Board | None:
            # if it has won already put it aside
            if self.rank != -1:
                return None
            self.marks[np.where(self.board == draw)] = 1
            row_sum = self.marks.sum(axis=0)
            col_sum = self.marks.sum(axis=1)
            if (np.any(row_sum == 5)) or (np.any(col_sum == 5)):
                self.winning_draw = draw
                return self
            return None

        def show(self, mark=False):
            print(f"Board-{self.name}")
            for i in range(self.board.shape[0]):
                if mark:
                    print(self.marks[i, :])
                else:
                    print(self.board[i, :])

    draws = [int(val) for val in inp_lines[0].strip().split(",")]
    boards: list[Board] = []

    for i in range(2, len(inp_lines), 6):
        boards.append(Board(i - 1, inp_lines[i : i + 5]))

    # play game
    winner = None
    rank = 1
    for draw in draws:
        for board in boards:
            winner = board.play(draw)
            if winner:
                board.rank = rank
                rank += 1

    last_winner = max(boards, key=lambda b: b.rank)

    winner_sum = last_winner.board[np.where(last_winner.marks != 1)].sum()

    last_winner.show()
    print(last_winner.winning_draw)
    print(winner_sum)

    end_time = time.time()
    print(f"total time taken {end_time - start_time}")

    return winner_sum * last_winner.winning_draw
