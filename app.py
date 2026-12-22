from flask import Flask, render_template, session, request, redirect, url_for
import secrets

from game import Game
from score import Score

app = Flask(__name__)
# Секретный ключ нужен Flask для подписи сессионных cookie.
# secrets.token_hex(16) создаёт случайный ключ длиной 32 шестнадцатеричных символа.
# При перезапуске сервера ключ изменится, а старая сессия перестанет действовать.
app.secret_key = secrets.token_hex(16)

# Все возможные победные линии. Числа - индексы клеток в списке board:
# 0 1 2
# 3 4 5
# 6 7 8

def read_game_for_session(saved):
    if 'board' not in saved:
        return Game()

    score = Score(
        score_x=saved.get('score_x', 0),
        score_0=saved.get('score_0', 0),
        score_draw=saved.get('score_draw', 0)
    )

    game = Game()
    game.score = Score(
        score_x=saved.get('score_x', 0),
        score_0=saved.get('score_0', 0),
        score_draw=saved.get('score_draw', 0)
    )

    game.board = saved['board'].copy()
    game.winner = saved['winner']
    game.player = saved['player']
    game.last_move = saved['last_move']

@app.route('/')
def index():
    game = read_game_for_session(session)

    # Передаём данные сессии в HTML-шаблон templates/index.html.
    return render_template(
        'index.html',
        board=game.board,
        player=game.player,
        winner=game.winner,
        winning_cells=game.winning_cells(),
        last_move=game.last_move,
        score_x=game.score.score_x,
        score_0=game.score.score_0,
        score_draw=game.score.score_draw
    )


@app.route('/move', methods=['POST'])
def move():
    # request.form.get(..., type=int) сразу пытается получить целое число.
    # Если значения нет или оно нечисловое, cell будет None.
    # Проверка диапазона исключает отрицательные индексы и числа больше 8.
    cell = request.form.get('cell', type=int)
    if cell is None or not 0 <= cell <= 8:
        return redirect(url_for('index'))

    # Сохраняем текущие значения в локальные переменные.
    board = session['board']
    player = session['player']
    winner = session['winner']

    # Ход разрешён только в пустую клетку и только до окончания партии.
    if board[cell] == ' ' and winner is None:
        board[cell] = player
        winner = check_winner(board)

        # Если победителя нет, но пустых клеток не осталось, фиксируем ничью.
        if winner is None and ' ' not in board:
            winner = 'draw'
            session['score_draw'] += 1
        # Если игра продолжается, передаём ход другому игроку.
        elif winner is None:
            player = '0' if player == 'X' else 'X'
        # Если появился победитель, увеличиваем только его счёт.
        elif winner == 'X':
            session['score_x'] += 1
        elif winner == '0':
            session['score_0'] += 1

        # Записываем изменившиеся значения обратно в сессию.
        session['board'] = board
        session['player'] = player
        session['winner'] = winner
        # Шаблон добавит mark--new только этой клетке, поэтому старые символы
        # не будут повторно «выпрыгивать» после каждого нового хода.
        session['last_move'] = cell

    # После POST перенаправляем на главную страницу: это схема Post/Redirect/Get.
    # При обычном обновлении страницы браузер не отправит тот же ход повторно.
    return redirect(url_for('index'))


@app.route('/reset')
def reset():
    # Начинаем новую партию с тем же первым ходом X.
    session['board'] = [' '] * 9
    session['player'] = 'X'
    session['winner'] = None
    session['last_move'] = None

    # Счётчики побед и ничьих здесь специально не изменяются.
    return redirect(url_for('index'))


@app.route('/reset_score')
def reset_score():
    session['score_x'] = 0
    session['score_0'] = 0
    session['score_draw'] = 0
    session['board'] = [' '] * 9
    session['player'] = 'X'
    session['winner'] = None
    session['last_move'] = None

    return redirect(url_for('index'))


if __name__ == '__main__':
    # debug=True включает подробные ошибки и автоперезапуск при изменении кода.
    # Этот режим оставлен для локального обучения, а не для публикации в интернете.
    app.run(debug=True)
