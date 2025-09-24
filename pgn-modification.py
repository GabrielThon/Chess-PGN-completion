import random
import textwrap


def remove_located_move_from_game(input_pgn_path, output_pgn_path):
    with open(input_pgn_path) as f:
        pgn_text = f.read()

    # split header and movetext
    header, moves_text = pgn_text.split("\n\n", 1)

    tokens = moves_text.split()
    move_indices = [i for i, t in enumerate(tokens) if t not in ('1-0', '0-1', '1/2-1/2', '*')]

    # pick a random move to replace
    removed_index = random.choice(move_indices)

    # replace the move
    old_token = tokens[removed_index]
    if '.' in old_token:
        # move number + move, e.g. 1.e4
        num, move = old_token.split('.', 1)
        tokens[removed_index] = f"{num}...."
    else:
        tokens[removed_index] = "..."

    movetext = " ".join(tokens)
    wrapped = "\n".join(textwrap.wrap(movetext, width=80))

    # reconstruct PGN
    with open(output_pgn_path, "w") as f:
        f.write(header + "\n\n" + wrapped + "\n")


if __name__ == "__main__":
    remove_located_move_from_game("pgn-examples/Morphy-game1.pgn", "pgn-examples/Morphy-game1-altered.pgn")
