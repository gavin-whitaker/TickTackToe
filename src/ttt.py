from LUT import LUT
from ai import (
    open_cells,
    first_open_cell,
    strategy_dumb,
    strategy_random,
    strategy_optimal
)
from engine import(
    make_board,
    place,
    horizontal_winner,
    vertical_winner,
    diagonal_winner,
    winner,
    human_turn,
    cpu_turn,
    pos_to_rowcol,
    rowcol_to_pos,
    open_cells,
    first_open_cell,
    full,
    keep_playing,
    cpu_vs_cpu,
    cpu_vs_human,
    human_vs_human,
    human_vs_cpu,
    game)
from interface import (
    logo,
    show,
    get_human_move,
    player_select,
    black,
    red,
    green,
    yellow,
    blue,
    magenta,
    cyan,
    white,
    color,
    home,
    clear,
)
import random
from time import sleep

if __name__ == '__main__':
    while True:
        logo()
        mode = player_select()
        if mode == 0:
            cpu_vs_cpu(strategy_optimal, strategy_optimal)
        elif mode == 1:
            human_vs_cpu(strategy_optimal)
        elif mode == 2:
            cpu_vs_human(strategy_optimal)
        elif mode == 3:
            human_vs_human()
        elif mode == 4:
            game(strategy_optimal, strategy_optimal)
        else:
            break
    print("Thanks for playing!")
