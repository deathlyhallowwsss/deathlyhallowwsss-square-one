import chess
from time import perf_counter
PIECE_VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 0
}
def evaluate_board(board):

    score = 0

    for square, piece in board.piece_map().items():

        value = PIECE_VALUES[piece.piece_type]

        file = chess.square_file(square)
        rank = chess.square_rank(square)

        centre = (
            7
            - abs(file - 3.5)
            - abs(rank - 3.5)
        )

        if piece.color == chess.WHITE:
            advancement = rank
        else:
            advancement = 7 - rank

        if piece.piece_type == chess.PAWN:

            value += 6 * advancement
            value += 4 * centre

        elif piece.piece_type == chess.KNIGHT:

            value += 10 * centre

        elif piece.piece_type == chess.BISHOP:

            value += 6 * centre

        elif piece.piece_type == chess.KING:

            if board.queens:
                value -= 8 * centre

        if piece.color == chess.WHITE:
            score += value
        else:
            score -= value

    return score
def minimax(board, depth, alpha, beta, deadline):

    if perf_counter() >= deadline:
        raise TimeoutError

    if board.is_checkmate():

        if board.turn == chess.WHITE:
            return -100000 - depth

        return 100000 + depth

    if (
        board.is_stalemate()
        or board.is_insufficient_material()
        or board.halfmove_clock >= 100
    ):
        return 0

    if depth == 0:
        return evaluate_board(board)

    moves = sorted(
        board.legal_moves,
        key=board.is_capture,
        reverse=True
    )

    if board.turn == chess.WHITE:

        best_score = float("-inf")

        for move in moves:

            board.push(move)

            try:
                score = minimax(
                    board,
                    depth - 1,
                    alpha,
                    beta,
                    deadline
                )

            finally:
                board.pop()

            best_score = max(best_score, score)

            alpha = max(alpha, best_score)

            if alpha >= beta:
                break

        return best_score

    else:

        best_score = float("inf")

        for move in moves:

            board.push(move)

            try:
                score = minimax(
                    board,
                    depth - 1,
                    alpha,
                    beta,
                    deadline
                )

            finally:
                board.pop()

            best_score = min(best_score, score)

            beta = min(beta, best_score)

            if alpha >= beta:
                break

        return best_score
def get_move(fen: str) -> str:

    deadline = perf_counter() + 0.70

    board = chess.Board(fen)

    legal_moves = list(board.legal_moves)

    if not legal_moves:
        return "0000"

    player = board.turn

    best_move = legal_moves[0]

    for depth in range(1, 9):

        try:

            current_best = best_move

            alpha = float("-inf")
            beta = float("inf")

            if player == chess.WHITE:
                best_score = float("-inf")
            else:
                best_score = float("inf")

            ordered_moves = sorted(
                legal_moves,
                key=lambda move: (
                    move == best_move,
                    board.is_capture(move)
                ),
                reverse=True
            )

            for move in ordered_moves:

                board.push(move)

                try:
                    score = minimax(
                        board,
                        depth - 1,
                        alpha,
                        beta,
                        deadline
                    )

                finally:
                    board.pop()

                if player == chess.WHITE:

                    if score > best_score:
                        best_score = score
                        current_best = move

                    alpha = max(alpha, best_score)

                else:

                    if score < best_score:
                        best_score = score
                        current_best = move

                    beta = min(beta, best_score)

            best_move = current_best

            if abs(best_score) >= 100000:
                break

        except TimeoutError:
            break

    return best_move.uci()
if __name__ == "__main__":

    board = chess.Board(
        "3r2k1/8/8/3p4/8/8/8/3Q2K1 w - - 0 1"
    )

    assert board.is_valid()

    print(board)

    selected_move = get_move(board.fen())

    print("Selected move:", selected_move)

    print(
        "Legal move:",
        chess.Move.from_uci(selected_move)
        in board.legal_moves
    )

    assert selected_move != "d1d5"

    print("Queen sacrifice avoided!")

    print("Minimax test passed!")
    starting_board = chess.Board()

    start = perf_counter()

    move = get_move(starting_board.fen())

    elapsed = perf_counter() - start

    print("Starting position move:", move)

    print(f"Execution time: {elapsed:.6f} seconds")

    assert chess.Move.from_uci(move) in starting_board.legal_moves
