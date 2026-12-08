from flask import Flask, render_template, session, request, redirect, url_for
import secrets


app = Flask(__name__)
# Секретный ключ нужен Flask для подписи сессионных cookie.
# secrets.token_hex(16) создаёт случайный ключ длиной 32 шестнадцатеричных символа.
# При перезапуске сервера ключ изменится, а старая сессия перестанет действовать.
app.secret_key = secrets.token_hex(16)

# Все возможные победные линии. Числа - индексы клеток в списке board:
# 0 1 2
# 3 4 5
# 6 7 8
win_comb = [
    (0, 1, 2),
    (1, 4, 7),
    (0, 4, 8),
    (0, 3, 6),
    (2, 5, 8),
    (2, 4, 6),
    (3, 4, 5),
    (6, 7, 8)
    ]


def check_winner(board):
    # Последовательно проверяем каждую из восьми комбинаций.
    for a, b, c in win_comb:
        # Запись a == b == c в Python означает a == b and b == c.
        # Дополнительная проверка != ' ' не даёт считать три пустые клетки победой.
        if board[a] == board[b] == board[c] and board[a] != ' ':
            # Возвращаем 'X' или '0' - символ, заполнивший победную линию.
            return board[a]

    # None означает, что победной линии пока нет.
    return None


@app.route('/')
def index():
    # При первом открытии страницы создаём начальное состояние игры.
    # При следующих посещениях условие False, поэтому текущая партия не сбрасывается.
    if 'board' not in session:
        session['board'] = [' '] * 9  # Девять пустых клеток игрового поля.
        session['player'] = 'X'       # Первым всегда ходит игрок X.
        session['winner'] = None      # В начале партии победителя ещё нет.
        session['last_move'] = None   # До первого хода анимировать нечего.
        session['score_x'] = 0
        session['score_0'] = 0
        session['score_draw'] = 0

    # Этот небольшой блок нужен только для CSS-подсветки победных клеток.
    # Он ничего не меняет в игре: победитель по-прежнему определяется в move()
    # исходной функцией ученика check_winner().
    winning_cells = []
    for a, b, c in win_comb:
        if session['board'][a] == session['board'][b] == session['board'][c] == session['winner']:
            winning_cells = [a, b, c]
            break

    # Передаём данные сессии в HTML-шаблон templates/index.html.
    return render_template(
        'index.html',
        board=session['board'],
        player=session['player'],
        winner=session['winner'],
        winning_cells=winning_cells,
        last_move=session['last_move'],
        score_x=session['score_x'],
        score_0=session['score_0'],
        score_draw=session['score_draw']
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
