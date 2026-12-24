from score import Score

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
        self.score = Score()
        self.last_move = None

    def make_move(self, cell): # Попытка сделать ход в ячейку cell
        if self.board[cell] != " " or self.winner is not None:
            return False

        self.board[cell] = self.player
        self.last_move = cell
        self.winner = self.check_winner()

        if self.winner is None:
            self.player = '0' if self.player == 'X' else 'X'
        # Если появился победитель, увеличиваем только его счёт.
        else:
            self.score.recod(self.winner)
        return True


    def check_winner(self):
        cells = self.winning_cells()
        if cells:
            return self.board[cells[0]]
        # None означает, что победной линии пока нет.
        return None

    def reset(self):
        self.board = [" "] * 9
        self.player = "X"
        self.winner = None
        self.last_move = None

    def winning_cells(self):
        # Последовательно проверяем каждую из восьми комбинаций.
        for a, b, c in WIN_PATTERNS:
            # Запись a == b == c в Python означает a == b and b == c.
            # Дополнительная проверка != ' ' не даёт считать три пустые клетки победой.
            if self.board[a] == self.board[b] == self.board[c] and self.board[a] != ' ':
                # Возвращаем 'X' или '0' - символ, заполнивший победную линию.
                return a, b, c
            return ()