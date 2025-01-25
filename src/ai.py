# Gavin Whitaker
#    ___   ____  ______
#   / _ | /  _/ /_  __/__ ___ ___ _
#  / __ |_/ /    / / / -_) _ `/  ' \
# /_/ |_/___/   /_/  \__/\_,_/_/_/_/

# Gavin Whitaker
#               Copyright © DuckieCorp. All Rights Reserved.
#
#  Everyone is permitted to copy and distribute verbatim copies of this
#      license document, but changing or removing it isn't allowed.
#
#                       __     TERMS AND CONDITIONS
#                     /` ,\__
#                    |    ).-' 0. "Copyright" applies to other kinds of
#                   / .--'        works, such as coin-op arcade machines,
#                  / /            novelty T-shirts (both offensive and
#    ,      _.==''`  \            inoffensive), macrame, and warm (but
#  .'(  _.='         |            not frozen) desserts.
# {   ``  _.='       |         1. "The Program" refers to any copyrightable
#  {    \`     ;    /             work, recipe, or social media post
#   `.   `'=..'  .='              licensed under this License.
#     `=._    .='              2. "Licensees" and "recipients" may be
#  jgs  '-`\\`__                  individuals, organizations, or both;
#           `-._(                 further, they may be artificially or
#                                 naturally sentient (or close enough).


#    ___   ____  ______
#   / _ | /  _/ /_  __/__ ___ ___ _
#  / __ |_/ /    / / / -_) _ `/  ' \
# /_/ |_/___/   /_/  \__/\_,_/_/_/_/

import random
from LUT import LUT

def open_cells(b):
    """ Returns a tuple of the unmarked cells in a Tic-Tac-Toe board """
    cs = []
    for p in b:
        if type(p) is int:
            cs.append(p)
    return tuple(cs)


def first_open_cell(b):
    """ Return the ID of the first unmarked cell in a Tic-Tac-Toe board """
    cs = open_cells(b)
    if cs != []:
        return cs[0]
    else:
        return None


def strategy_dumb(b):
    """Picks the first open square

    If it happens that NO squares are left, this function returns None, by default.
    However, that should never happen.  In a "real" game at least one square is
    always open, and the return statement will ALWAYS be reached.
    """
    return first_open_cell(b)


def strategy_random(b):
    """Picks an open square at random

    If it happens that NO squares are left, this function will raise IndexError.
    However, that should never happen.  In a "real" game at least one square is
    always open.
    """
    return random.choice(open_cells(b))



def strategy_optimal(b):
    """
    The AI picks the optimal move by consulting a Machine Learning-trained model.
    Technically it's just a Look-Up Table (LUT), but it was made with a
    program, so it was basically "learned" by a machine.

    For variety's sake, X's first play is chosen at random.

    After that, the current board state is searched for in the LUT, which is a
    tuple of 9 sub-tables.  When a matching state is found, the index # of the
    sub-table indicates which move to take.

    Example: suppose the current game board looks like this:
        ('O', 2, 3, 'O', 5, 'X', 7, 'X', 'X')

    There are 3 X's and two O's; it is O's turn.  This board is found under
    sub-table 6 of the LUT.  This means that 'O' should mark square 7 (6 + 1)
    of the game board (the +1 is because Python tuples start at 0 while the
    first cell of the board is #1).

    Every legal game state is in the LUT.  I am 99% positive it is impossible
    to reach the final `return False` statement at the end of the function.
    """

    if "X" not in b:
        return random.choice(open_cells(b))
    for i in range(len(LUT)):
        for pos in b:
            if type(pos) is int:
                for j in range(len(LUT[i])):
                    if b == LUT[i][j]:
                        return i + 1
    print("If you see this message, the AI does not recognize the current board\n" + str(b))
    return False

