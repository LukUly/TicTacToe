class Score:

    def __init__(self, score_x=0, score_0=0, score_draw=0):
        self.score_x = score_x
        self.score_0 = score_0
        self.score_draw = score_draw

    def recod(self, winner):
        if winner == 'X':
            self.score_x += 1
        elif winner == 'O':
            self.score_0 += 1
        elif winner == 'draw':
            self.score_draw += 1
        else:
            raise ValueError('Invalid winner')

    def reset(self):
        self.score_x = 0
        self.score_0 = 0
        self.score_draw = 0


