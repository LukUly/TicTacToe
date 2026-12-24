from os import write

from flask import Flask, render_template, session, request, redirect, url_for
import secrets

from game import Game
from score import Score

app = Flask(__name__)
# Секретный ключ нужен Flask для подписи сессионных cookie.
# secrets.token_hex(16) создаёт случайный ключ длиной 32 шестнадцатеричных символа.
# При перезапуске сервера ключ изменится, а старая сессия перестанет действовать.
app.secret_key = secrets.token_hex(16)

def read_game_for_session(saved):
    if 'board' not in saved:
        return Game()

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
    return game

def write_game_to_session(game, saved):
    saved['board'] = game.board.copy()
    saved['winner'] = game.winner
    saved['player'] = game.player
    saved['last_move'] = game.last_move
    saved['score_x'] = game.score.score_x
    saved['score_0'] = game.score.score_0
    saved['score_draw'] = game.score.score_draw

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
    game = read_game_for_session(session)
    cell = request.form.get('cell', type=int)
    move_accepted = game.make_move(cell)
    if move_accepted:
        write_game_to_session(game, session)
    return redirect(url_for('index'))


@app.route('/reset')
def reset():
    game = read_game_for_session(session)
    game.reset()
    write_game_to_session(game, session)
    return redirect(url_for('index'))


@app.route('/reset_score')
def reset_score():
    game = Game()
    write_game_to_session(game, session)
    return redirect(url_for('index'))


if __name__ == '__main__':
    # debug=True включает подробные ошибки и автоперезапуск при изменении кода.
    # Этот режим оставлен для локального обучения, а не для публикации в интернете.
    app.run(debug=True)
