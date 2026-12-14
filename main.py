from pygame_othello import PygameOthello
from basic_minimax_bot import BasicMinimaxBot
from advanced_bot import AdvancedBot


BLACK = AdvancedBot()
WHITE = BasicMinimaxBot()


if __name__ == "__main__":
    app = PygameOthello(black=BLACK, white=WHITE)
    app.run()
