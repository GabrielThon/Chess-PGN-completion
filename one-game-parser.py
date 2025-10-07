import re
from chess.models.game import Game


def play_game_up_to_unknown_move(movelist):
    game = Game()

    for i, move in enumerate(movelist):
        if move == "":
            # return both the game and the remaining moves after the blank one
            return game, movelist[i + 1:]
        game.apply_move(move)

    # if there’s no empty string at all, return the full game and empty remainder
    return game, []


def explore_filling_moves(game: Game, remaining_moves):
    position = game.current_position
    possible_filling_moves = set()
    for piece in position.legal_moves_:
        for filling_move in position.legal_moves_[piece]:
            aftermove_position = position.make_move(filling_move)[0]
            aftermove_position.compute_legal_moves()
            try:
                for move in remaining_moves:
                    aftermove_position = aftermove_position.make_move(move)[0]
                    aftermove_position.compute_legal_moves()
            except (AssertionError, ValueError):
                continue
            else:
                possible_filling_moves.add(filling_move.base_notation)
    return possible_filling_moves


def pgn_to_move_list(input_pgn_path) -> list[str]:
    with open(input_pgn_path) as f:
        pgn_text = f.read()

    header, moves_text = pgn_text.split("\n\n", 1)
    tokens = moves_text.split()
    return [remove_move_number(t) for t in tokens if t not in ('1-0', '0-1', '1/2-1/2', '*')]


def remove_move_number(token: str) -> str:
    # If the move is unknown(ex : "11....")
    if re.fullmatch(r'\d+\.*', token):
        return ""
    # Otherwise, strip the number and dots
    return re.sub(r'^\d+\.*', '', token)


if __name__ == "__main__":
    moves = pgn_to_move_list("pgn-examples/Morphy-game1-altered.pgn")
    # print(moves)
    game, remaining_moves = play_game_up_to_unknown_move(moves)
    possible_filling_moves = explore_filling_moves(game, remaining_moves)
    print(possible_filling_moves)
