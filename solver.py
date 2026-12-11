
class ExpectimaxSolver:

    def __init__(self, depth=3):
        self.depth = depth

    # Simulate movement without changing the actual game
    def move_board(self, board, direction):

        old_board = [row[:] for row in board]
        size = 4
        new_board = [row[:] for row in board]

        def slide(row):
            numbers = [x for x in row if x != 0]
            result = []
            i = 0

            while i < len(numbers):
                if i + 1 < len(numbers) and numbers[i] == numbers[i + 1]:
                    result.append(numbers[i] * 2)
                    i += 2
                else:
                    result.append(numbers[i])
                    i += 1

            return result + [0] * (size - len(result))

        if direction in ("left", "right"):

            for r in range(size):
                row = new_board[r][:]

                if direction == "right":
                    row.reverse()

                row = slide(row)

                if direction == "right":
                    row.reverse()

                new_board[r] = row

        else:

            for c in range(size):
                column = [new_board[r][c] for r in range(size)]

                if direction == "down":
                    column.reverse()

                column = slide(column)

                if direction == "down":
                    column.reverse()

                for r in range(size):
                    new_board[r][c] = column[r]

        if new_board == old_board:
            return None

        return new_board

    # Evaluate the quality of a board
    def evaluate(self, board):

        empty = sum(
            1 for row in board for value in row
            if value == 0
        )

        values = [
            value for row in board for value in row
        ]

        maximum = max(values)

        smoothness = 0

        for r in range(4):
            for c in range(4):

                value = board[r][c]

                if value == 0:
                    continue

                if c < 3 and board[r][c + 1] != 0:
                    smoothness -= abs(
                        value - board[r][c + 1]
                    )

                if r < 3 and board[r + 1][c] != 0:
                    smoothness -= abs(
                        value - board[r + 1][c]
                    )

        return (
            empty * 100
            + maximum * 2
            + smoothness * 0.1
        )

    # Expectimax search
    def expectimax(self, board, depth, is_player):

        if depth == 0:
            return self.evaluate(board)

        if is_player:

            best = float("-inf")
            found_move = False

            for direction in ["left", "right", "up", "down"]:

                new_board = self.move_board(
                    board, direction
                )

                if new_board is None:
                    continue

                found_move = True

                value = self.expectimax(
                    new_board, depth - 1, False
                )

                best = max(best, value)

            if not found_move:
                return self.evaluate(board)

            return best

        else:

            empty = [
                (r, c)
                for r in range(4)
                for c in range(4)
                if board[r][c] == 0
            ]

            if not empty:
                return self.evaluate(board)

            total = 0

            for r, c in empty:

                for tile, probability in [(2, 0.9), (4, 0.1)]:

                    new_board = [row[:] for row in board]
                    new_board[r][c] = tile

                    total += probability * self.expectimax(
                        new_board, depth, True
                    )

            return total / len(empty)

    # Find the best move
    def best_move(self, board):

        best_direction = None
        best_score = float("-inf")

        for direction in ["left", "right", "up", "down"]:

            new_board = self.move_board(
                board, direction
            )

            if new_board is None:
                continue

            score = self.expectimax(
                new_board, self.depth - 1, False
            )

            if score > best_score:
                best_score = score
                best_direction = direction

        return best_direction
              
