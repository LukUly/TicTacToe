WIN_PATTERNS = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # горизонтали
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # вертикали
    (0, 4, 8), (2, 4, 6)  # диагонали
]

class Game:

    def __init__(self): # Инициализация игровых сущностей.
        self.board = [" "] * 9
        self.player = "X"
        self.winner = None
        self.score_x = 0
        self.score_0 = 0
        self.score_draw = 0

    def make_move(self, cell): # Попытка сделать ход в ячейку cell
        if self.board[cell] != " " or self.winner is not None:
            return False

        self.board[cell] = self.player
        self.winner = self.check_winner()


    def check_winner(self):
        # Последовательно проверяем каждую из восьми комбинаций.
        for a, b, c in WIN_PATTERNS:
            # Запись a == b == c в Python означает a == b and b == c.
            # Дополнительная проверка != ' ' не даёт считать три пустые клетки победой.
            if self.board[a] == self.board[b] == self.board[c] and self.board[a] != ' ':
                # Возвращаем 'X' или '0' - символ, заполнивший победную линию.
                return self.board[a]

        # None означает, что победной линии пока нет.
        return None

    def reset(self):
        pass

