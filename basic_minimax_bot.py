import math

from othello import Othello


WEIGHTS = [
    [100, -20, 10, 5, 5, 10, -20, 100],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [10, -2, -1, -1, -1, -1, -2, 10],
    [5, -2, -1, -1, -1, -1, -2, 5],
    [5, -2, -1, -1, -1, -1, -2, 5],
    [10, -2, -1, -1, -1, -1, -2, 10],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [100, -20, 10, 5, 5, 10, -20, 100],
]


class BasicMinimaxBot:
    def __init__(self, name: str = "BasicMinimaxBot", depth: int = 4):
        self.name = name
        self.depth = depth
        self.nodes_visited = 0


    def choose_move(self, game: Othello) -> tuple[int, int]:
        self.nodes_visited = 0
        me = game.current_player
        other = 'W' if me == 'B' else 'B'
        best_score = -math.inf
        best_move = None

        for move in game.get_legal_moves()[game.current_player]:
            game.make_move(*move)
            score = self._minimax(game, self.depth - 1, False, me, other, best_score, math.inf)
            game.undo_move(*move)
            if score > best_score:
                best_score = score
                best_move = move

        return best_move


    def _minimax(self, game: Othello, depth: int, is_maximizing: bool, me: str, other: str, alpha: float, beta: float) -> int:
        self.nodes_visited += 1
        if depth == 0 or game.is_terminal():
            return self._score(game, me, other)
        is_maximizing = game.current_player == me

        if is_maximizing:
            maxEval = -math.inf
            for move in game.get_legal_moves()[game.current_player]:
                game.make_move(*move)
                score = self._minimax(game, depth - 1, False, me, other, alpha, beta)
                game.undo_move(*move)
                maxEval = max(maxEval, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
            return maxEval

        else:
            minEval = math.inf
            for move in game.get_legal_moves()[game.current_player]:
                game.make_move(*move)
                score = self._minimax(game, depth - 1, True, me, other, alpha, beta)
                game.undo_move(*move)
                minEval = min(minEval, score)
                beta = min(beta, score)
                if beta <= alpha:
                    break
            return minEval


    def _score(self, game: Othello, me: str, other: str) -> int:
        score = 0
        for r in range(8):
            for c in range(8):
                if game.board[r][c] == me:
                    score += WEIGHTS[r][c]
                elif game.board[r][c] == other:
                    score -= WEIGHTS[r][c]
        return score
