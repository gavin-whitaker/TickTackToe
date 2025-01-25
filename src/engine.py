# Gavin Whitaker
#    ____          _            ______
#   / __/__  ___ _(_)__  ___   /_  __/__ ___ ___ _
#  / _// _ \/ _ `/ / _ \/ -_)   / / / -_) _ `/  ' \
# /___/_//_/\_, /_/_//_/\__/   /_/  \__/\_,_/_/_/_/
#          /___/
from interface import logo, show, get_human_move, player_select, black, red, green, yellow, blue, magenta, cyan, white, color, home, clear
from time import sleep
CPU_DELAY = 0.75

def make_board():
    """
    The initial board is a 3-tuple of 3-tuples, where each tuple is one row
    """
    return tuple([1, 2, 3, 4, 5, 6, 7, 8, 9])


def place(board, position, player):
    """
    Accepts: a game board (tuple), position (integer), and a player's identity ("X" or "O")
    Return a copy of the board with that player's mark put into the requested
    position, iff a player's mark isn't already present there.

    Otherwise, return False
    """
    if not 1 <= position <= 9:
        # player requested an out-of-bounds position
        return False

    # convert position into (row, col) coordinates
    placement = pos_to_rowcol(position)

    if board[placement] != 'X' and board[placement] != 'O':
        # construct a brand new board
        new = []
        for n in board:
            new.append(n)
        new[placement] = player
        # Always maintain the board as a tuple to guarantee that it
        # can never be accidentally modified
        return tuple([new[0], new[1], new[2], new[3], new[4], new[5], new[6], new[7], new[8]])
    else:
        return False


def horizontal_winner(board):
    """
    Determines which player has won a game with a horizontal triple.
    Input: a 2D game board.
    Return: 'X' or 'O' when there is a winner, or False when no player has 3 in
    a horizontal row

    The code we arrived at borders on being too clever for our own good, and
    bears some explanation.

    The first line checks whether the three cells in the top row are all the
    same.  This is ONLY true when the same player has played their mark there.
    The `and` conjunction at the end of each sub-clause might look useless, but
    is very important.  It returns the letter of the winning player:
        https://docs.python.org/3/reference/expressions.html#boolean-operations

    Without it, this function could only return 'True' or 'False', merely
    indicating that SOMEBODY won the game instead of stating who the winner is.
    """

    return (board[0] == board[1] == board[2] and board[2]) \
        or (board[3] == board[4] == board[5] and board[5]) \
        or (board[6] == board[7] == board[8] and board[8])


def vertical_winner(board):
    """
    Determines which player has won a game with a vertical triple
    """
    return (board[0] == board[3] == board[6] and board[6]) \
        or (board[1] == board[4] == board[7] and board[7]) \
        or (board[2] == board[5] == board[8] and board[8])


def diagonal_winner(board):
    """
    Determines which player has won a game with a diagonal triple
    """
    return (board[0] == board[4] == board[8] and board[8]) \
        or (board[6] == board[4] == board[2] and board[2])


def winner(board):
    """
    Returns the winner of the game (if any), or False when there is no winner
    """
    return horizontal_winner(board) or vertical_winner(board) or diagonal_winner(board)


def human_turn(board, letter):
    """
    Return False if the game is over,
           True to keep playing
    """
    while True:
        choice = get_human_move(board, letter)
        if choice is False:
            return False
        new_board = place(board, choice, letter)
        if not new_board:
            if letter == 'X':
                print(red("You can't play at {}!".format(choice)))
            else:
                print(cyan("You can't play at {}!".format(choice)))
        else:
            return new_board


def cpu_turn(board, letter, strategy, verbose=True):
    if letter == "X":
        color = red
    else:
        color = cyan
    if verbose:
        print(color("CPU {} is taking its turn...".format(letter)), end=' ', flush=True)
    sleep(CPU_DELAY)
    choice = strategy(board)
    if verbose:
        print(color("playing on {}\n".format(choice)))
    return place(board, choice, letter)


def pos_to_rowcol(position):
    """
    Given a TicTacToe board position (int),
    Return a tuple(row, col)

    Inverse of the function rowcol_to_pos()
    """
    cell = position - 1
    place = cell
    return cell


def rowcol_to_pos(position):
    """
    Given a row and column (as a tuple)
    Return a TicTacToe board position (int)

    Inverse of the function pos_to_rowcol()
    """

    pos = position[0]
    return pos + 1


def open_cells(board):
    """ Returns a tuple of the unmarked cells in a Tic-Tac-Toe board """
    openings = []
    for n in range(len(board)):
        if board[n] != 'X' and board[n] != 'O':
            # convert (row,col) into a number
            openings.append(rowcol_to_pos([n]))
    return openings


def first_open_cell(board):
    """ Return the ID of the first unmarked cell in a Tic-Tac-Toe board """
    cells = open_cells(board)
    if cells != []:
        return cells[0]
    else:
        return None


def full(board):
    return open_cells(board) == ()


def keep_playing(board):
    """
    Accepts a board or False as input
           board: take another turn
           False: the user has requested to quit the game
    Return False if the game is over for any reason (quitting, win, lose or draw),
           or a new board to keep playing
    """
    if not board:
        return False
    who = winner(board)
    if who == "X":
        print(red("\n{} is the winner!\n".format(who)))
        return False
    elif who == "O":
        print(cyan("\n{} is the winner!\n".format(who)))
        return False
    elif full(board) or open_cells(board) == []:
        print(green("\nStalemate.\n"))
        return False
    else:
        return board


def cpu_vs_cpu(strategy_x, strategy_o):
    """Game mode 0: run the game between two CPU opponents"""
    board = make_board()
    while True:
        show(board)
        board = cpu_turn(board, 'X', strategy_x)
        if not keep_playing(board):
            break
        show(board)
        board = cpu_turn(board, 'O', strategy_o)
        if not keep_playing(board):
            break
    show(board)


def cpu_vs_human(cpu_strategy):
    board = make_board()
    while True:
        show(board)
        board = cpu_turn(board, 'X', cpu_strategy)
        if not keep_playing(board):
            break
        board = human_turn(board, 'O')
        if not keep_playing(board):
            break
    show(board)


def human_vs_human():
    board = make_board()
    while True:
        board = human_turn(board, 'X')
        if not keep_playing(board):
            break
        board = human_turn(board, 'O')
        if not keep_playing(board):
            break
    show(board)


def human_vs_cpu(cpu_strategy):
    board = make_board()
    while True:
        board = human_turn(board, 'X')
        if not keep_playing(board):
            break
        show(board)
        board = cpu_turn(board, 'O', cpu_strategy)
        if not keep_playing(board):
            break
    show(board)


def game(strategy_x, strategy_o):
    global CPU_DELAY
    clear()
    print(green("GREETINGS PROFESSOR FALKEN\n"))
    sleep(CPU_DELAY)
    print(green("SHALL WE PLAY A GAME?\n"))
    sleep(CPU_DELAY * 2)
    orig_delay = CPU_DELAY
    clear()
    for _ in range(40):
        board = make_board()
        clear()
        while True:
            if CPU_DELAY > 0.025:
                CPU_DELAY *= 0.95
            home()
            show(board)
            board = cpu_turn(board, 'X', strategy_x, verbose=False)
            if not keep_playing(board):
                break
            home()
            show(board)
            board = cpu_turn(board, 'O', strategy_o, verbose=False)
            if not keep_playing(board):
                break
        clear()
        show(board)
        keep_playing(board)
        sleep(CPU_DELAY)
    CPU_DELAY = orig_delay
    sleep(CPU_DELAY)
    print(green("A STRANGE GAME.\n"))
    sleep(CPU_DELAY * 2)
    print(green("THE ONLY WINNING MOVE IS NOT TO PLAY.\n"))
    sleep(CPU_DELAY * 2)
    print(green("HOW ABOUT A NICE GAME OF CHESS?\n"))
    sleep(CPU_DELAY * 5)

