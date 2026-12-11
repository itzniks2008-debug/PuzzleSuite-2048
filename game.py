
import random


class Game2048:

    def __init__(self):
        self.size = 4
        self.score = 0
        self.board = [[0] * 4 for _ in range(4)]

        self.add_tile()
        self.add_tile()

    # Generate a random tile
    def add_tile(self):
        empty = [
            (r, c)
            for r in range(4)
            for c in range(4)
            if self.board[r][c] == 0
        ]

        if empty:
            r, c = random.choice(empty)
            self.board[r][c] = (
                4 if random.random() < 0.1 else 2
            )

    # Merge tiles towards left
    def slide_left(self, row):
        numbers = [n for n in row if n != 0]

        result = []
        gained = 0
        i = 0

        while i < len(numbers):

            if (
                i + 1 < len(numbers)
                and numbers[i] == numbers[i + 1]
            ):
                merged = numbers[i] * 2
                result.append(merged)
                gained += merged
                i += 2

            else:
                result.append(numbers[i])
                i += 1

        result += [0] * (4 - len(result))

        return result, gained

    # Move tiles in any direction
    def move(self, direction):

        old_board = [row[:] for row in self.board]
        gained = 0

        if direction in ("left", "right"):

            for r in range(4):
                row = self.board[r][:]

                if direction == "right":
                    row.reverse()

                new_row, points = self.slide_left(row)

                if direction == "right":
                    new_row.reverse()

                self.board[r] = new_row
                gained += points

        elif direction in ("up", "down"):

            for c in range(4):

                column = [
                    self.board[r][c] for r in range(4)
                ]

                if direction == "down":
                    column.reverse()

                new_column, points = self.slide_left(column)

                if direction == "down":
                    new_column.reverse()

                for r in range(4):
                    self.board[r][c] = new_column[r]

                gained += points

        else:
            return False

        if self.board != old_board:
            self.score += gained
            self.add_tile()
            return True

        return False

    # Check if player reached 2048
    def has_won(self):
        return any(
            2048 in row for row in self.board
        )

    # Check if no more moves are possible
    def is_game_over(self):

        for r in range(4):
            for c in range(4):

                if self.board[r][c] == 0:
                    return False

                if c < 3:
                    if self.board[r][c] == self.board[r][c + 1]:
                        return False

                if r < 3:
                    if self.board[r][c] == self.board[r + 1][c]:
                        return False

        return True

    # Restart the game
    def restart(self):
        self.__init__()
      
