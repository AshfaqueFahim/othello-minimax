import sys
import time
import pygame

from othello import Othello


WIDTH, HEIGHT = 600, 600
CELL_SIZE = 75
BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
X_COLOR = (84, 84, 84)
O_COLOR = (242, 235, 211)


class PygameOthello:
    def __init__(self, black=None, white=None):
        """
        Pass None for a Human player, or pass a Bot instance (BasicMinimaxBot / AdvancedBot).
        Example 1 (Human vs AI): PygameOthello(black=None, white=AdvancedBot())
        Example 2 (Bot vs Bot):  PygameOthello(black=AdvancedBot(), white=BasicMinimaxBot())
        """
        pygame.init()
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.game = Othello()
        self.players = {'B': black, 'W': white}
        self.last_status = "Your Turn (B) - Press R to Reset"


    def draw_board(self):
        self.screen.fill(BG_COLOR)
        for i in range(1, 8):
            pygame.draw.line(self.screen, LINE_COLOR, (0, i * CELL_SIZE), (WIDTH, i * CELL_SIZE), 2)
            pygame.draw.line(self.screen, LINE_COLOR, (i * CELL_SIZE, 0), (i * CELL_SIZE, HEIGHT), 2)

        for r in range(8):
            for c in range(8):
                mark = self.game.board[r][c]
                center_x = c * CELL_SIZE + CELL_SIZE // 2
                center_y = r * CELL_SIZE + CELL_SIZE // 2
                if mark == 'B':
                    pygame.draw.circle(self.screen, X_COLOR, (center_x, center_y), CELL_SIZE // 2 - 6)
                elif mark == 'W':
                    pygame.draw.circle(self.screen, O_COLOR, (center_x, center_y), CELL_SIZE // 2 - 6)


    def run(self):
        while True:
            active_agent = self.players[self.game.current_player]


            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()


                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    self.game = Othello()
                    self.last_status = "Game Reset! Press R anytime."


                # TODO 4: Handle Human Mouse Clicks
                # Check if:
                #   1. event.type == pygame.MOUSEBUTTONDOWN
                #   2. active_agent is None (meaning it is a human's turn)
                #   3. not self.game.is_terminal()
                # Convert event.pos (x, y) into (row, col) using CELL_SIZE (200),
                # and call self.game.make_move(row, col) if the move is legal!
                if event.type == pygame.MOUSEBUTTONDOWN and active_agent is None and not self.game.is_terminal():
                    row = event.pos[1] // CELL_SIZE
                    col = event.pos[0]//CELL_SIZE
                    if (row, col) in self.game.get_legal_moves()[self.game.current_player]:
                        self.game.make_move(row, col)
                     

            # TODO 5: Handle AI Turn Execution & Profiling
            # Check if active_agent is not None and not self.game.is_terminal():
            #   1. Draw the current board first (`self.draw_board()`, `pygame.display.flip()`)
            #      so the human sees their move before the AI starts thinking!
            #   2. Record start_time = time.perf_counter()
            #   3. Get move = active_agent.choose_move(self.game)
            #   4. Calculate elapsed_ms = (time.perf_counter() - start_time) * 1000
            #   5. Call self.game.make_move(*move)
            #   6. Update self.last_status with nodes_visited and elapsed_ms!
            if active_agent is not None and not self.game.is_terminal():
                self.draw_board()
                pygame.display.flip()
                start_time = (time.perf_counter())
                move = active_agent.choose_move(self.game)
                elapsed_ms = (time.perf_counter() - start_time) * 1000
                self.game.make_move(*move)
                self.last_status = f"AI checked {active_agent.nodes_visited} nodes in {elapsed_ms:.1f} ms"

            # Update Window Caption
            if self.game.is_terminal():
                winner = self.game.check_winner()
                result = f"Winner: {winner}!" if winner else "Draw!"
                pygame.display.set_caption(f"GAME OVER - {result} | Press R to Restart")
            else:
                pygame.display.set_caption(self.last_status)


            self.draw_board()
            if self.game.is_terminal():
                winner = self.game.check_winner()
                if winner == 'Draw':
                    message = "Draw"
                elif self.players[winner] is not None and self.players[winner].name == "BasicMinimaxBot":
                    message = "AI won"
                else:
                    message = "Fahim won"
                font = pygame.font.Font(None, 60)
                text = font.render(message, True, (255, 0, 0))
                self.screen.blit(text, (WIDTH // 2 - text.get_width() // 2, HEIGHT // 2 - text.get_height() // 2))
            pygame.display.flip()
            self.clock.tick(60)
