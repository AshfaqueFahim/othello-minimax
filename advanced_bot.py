import copy
import math

from othello import Othello
from basic_minimax_bot import BasicMinimaxBot, WEIGHTS


class AdvancedBot:
    def __init__(self, name: str = "AdvancedBot", depth: int = 2, opp_depth: int = 5):
        self.name = name
        self.depth = depth
        self.nodes_visited = 0
        self.opp = BasicMinimaxBot(depth=opp_depth)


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
        is_maximizing = game.current_player == me

        if game.is_terminal():
            winner = game.check_winner()
            if winner == me:
                return 99999999
            if winner == other:
                return -99999999
            return 0

        if depth == 0:
            return self._score(game, me, other)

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
            move = self.opp.choose_move(game)
            game.make_move(*move)
            score = self._minimax(game, depth - 1, True, me, other, alpha, beta)
            game.undo_move(*move)
            return score


    def _num_moves(self, game: Othello, player: str) -> int:
        return len(game.get_legal_moves()[player])


    def _score(self, game: Othello, me: str, other: str) -> int:
        weights = copy.deepcopy(WEIGHTS)
        corners = [(0, 0), (0, 7), (7, 0), (7, 7)]
        for (cr, cc) in corners:
            if game.board[cr][cc] != ' ':
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        r = cr + dr
                        c = cc + dc
                        if 0 <= r < 8 and 0 <= c < 8 and (r, c) != (cr, cc):
                            weights[r][c] = 25

        score = 0
        for r in range(8):
            for c in range(8):
                if game.board[r][c] == me:
                    score += weights[r][c]
                elif game.board[r][c] == other:
                    score -= weights[r][c]

        score += 5 * (self._num_moves(game, me) - self._num_moves(game, other))
        return score
