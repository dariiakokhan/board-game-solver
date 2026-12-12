import graphviz
from Combinatorics import  whose_turn, winning_lines
from symmetry import get_generators
from symmetry_group import generate_group
from minimax import alphabeta

def board_view(board, n):
    str_board = ''
    i = 0
    for spot in board:
        if i == n:
            str_board += '\n'
            i = 0
        if spot == ' ':
            str_board += '·'
        else:
            str_board += spot
        i += 1
    return str_board


def game_tree(board, n, group, symbol, lines):
    graph = graphviz.Digraph(name='Game tree', format = 'png')
    cache = {}
    trace = {}
    alphabeta(board, lines, symbol, -2, 2, cache, group, trace)
    build_tree(graph, trace, n, symbol, 'start', 2, lines, cache, group)
    graph.view()


def build_tree(graph, trace, n, symbol, node_name, depth, lines, cache, group):
    board = trace.get('board')
    player = whose_turn(board)
    if player == symbol:
        text = 'MAX'
    else:
        text = 'MIN'
    score = alphabeta(board, lines, symbol, -2, 2, cache, group)
    if score == -1:
        color = '#FEE2E2'
    elif score == 1:
        color = '#DCFCE7'
    else:
        color = '#FEF3C7'
    graph.node(shape='box', name=node_name,
               label=f'{text}' + '\n' + board_view(board, n) + '\n' + f'Score: {score}',
               fontname='monospace', fillcolor=color, style='rounded,filled')

    if depth == 0:
        return None

    for idx, child in enumerate(trace['children']):
        name = node_name + '_' + str(idx)
        graph.edge(tail_name=node_name, head_name=name)
        build_tree(graph, child, n, symbol, name, depth-1, lines, cache, group)

    if trace['pruned']:
        graph.node(shape='box', name=f'{node_name}_pruned',
                    label='pruned' + '\n' + f'{len(trace["pruned"])} moves',
                    fontname='monospace', fillcolor='#FEE2E2', style='filled')
        graph.edge(tail_name=node_name, head_name=f'{node_name}_pruned', color='red', style='dashed')


#game_tree((' ',) * 9, 3, generate_group(get_generators(3, 3, False)), 'X')
game_tree(
    (' ',) * 9,
    3,
    generate_group(get_generators(3, 3, False)),
    'X',
    winning_lines(3, 3, 3, False)
)
