import re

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
    print(moves)
