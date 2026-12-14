DIRECTIONS = [
    (-1, 0),
    (1, 0),
    (0, -1),
    (0, 1),
    (-1, -1),
    (1, -1),
    (-1, 1),
    (1, 1),
]


class Othello:
    def __init__(self):
        self.board = [[' ' for _ in range(8)] for _ in range(8)]
        self.board[3][3] = 'W'
        self.board[3][4] = 'B'
        self.board[4][3] = 'B'
        self.board[4][4] = 'W'
        self.turn = 'B'
        self.check_pass = False
        self.past = []
        self.saved = None


    @property
    def current_player(self) -> str:
        if self.check_pass:
            self.check_pass = False
            other = 'W' if self.turn == 'B' else 'B'
            moves = self.get_legal_moves()
            if len(moves[self.turn]) == 0 and len(moves[other]) != 0:
                self.turn = other
        return self.turn


    def get_legal_moves(self) -> dict[str, list[tuple[int, int]]]:
        if self.saved is not None:
            return self.saved

        moves = {'B': [], 'W': []}

        for r in range(8):
            for c in range(8):
                piece = self.board[r][c]
                if piece == ' ':
                    continue
                other = 'W' if piece == 'B' else 'B'

                for (dr, dc) in DIRECTIONS:
                    er = r + dr
                    ec = c + dc
                    while 0 <= er < 8 and 0 <= ec < 8 and self.board[er][ec] == piece:
                        er += dr
                        ec += dc
                    if not (0 <= er < 8 and 0 <= ec < 8) or self.board[er][ec] != ' ':
                        continue

                    br = r - dr
                    bc = c - dc
                    while 0 <= br < 8 and 0 <= bc < 8 and self.board[br][bc] == piece:
                        br -= dr
                        bc -= dc
                    if 0 <= br < 8 and 0 <= bc < 8 and self.board[br][bc] == other:
                        if (er, ec) not in moves[other]:
                            moves[other].append((er, ec))

        self.saved = moves
        return moves



    def make_move(self, row: int, col: int) -> None:
        if self.board[row][col] != ' ':
            raise ValueError(f"Illegal move at ({row}, {col})")
        player = self.current_player
        other = 'W' if player == 'B' else 'B'

        flips = []
        for (dr, dc) in DIRECTIONS:
            r = row + dr
            c = col + dc
            line = []
            while 0 <= r < 8 and 0 <= c < 8 and self.board[r][c] == other:
                line.append((r, c))
                r += dr
                c += dc
            if 0 <= r < 8 and 0 <= c < 8 and self.board[r][c] == player:
                flips += line

        self.board[row][col] = player
        for (r, c) in flips:
            self.board[r][c] = player
        self.past.append((row, col, flips, player))
        self.saved = None

        self.turn = other
        self.check_pass = True


    def undo_move(self, row: int, col: int) -> None:
        row, col, flips, player = self.past.pop()
        other = 'W' if player == 'B' else 'B'
        self.board[row][col] = ' '
        for (r, c) in flips:
            self.board[r][c] = other
        self.turn = player
        self.check_pass = False
        self.saved = None



    def check_winner(self) -> str | None:
        moves = self.get_legal_moves()
        if len(moves['B']) != 0 or len(moves['W']) != 0:
            return None
        blacks = 0
        whites = 0
        for i in self.board:
            for k in i:
                if k == 'B':
                    blacks += 1
                elif k == 'W':
                    whites += 1
        if blacks > whites:
            return 'B'
        if whites > blacks:
            return 'W'
        return 'Draw'


    def is_terminal(self) -> bool:
        return self.check_winner() is not None
