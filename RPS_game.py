def play(player1, player2, num_games=100, verbose=False):
    score1 = 0
    score2 = 0
    counter = {"R": "P", "P": "S", "S": "R"}

    prev1, prev2 = "", ""
    history1, history2 = [], []

    for i in range(num_games):
        move1 = player1(prev2, history2)
        move2 = player2(prev1, history1)

        history1.append(move1)
        history2.append(move2)

        prev1, prev2 = move1, move2

        if move1 == move2:
            winner = "Tie"
        elif counter[move1] == move2:
            winner = "Player2"
            score2 += 1
        else:
            winner = "Player1"
            score1 += 1

        if verbose:
            print(
                f"Game {i+1}: Player1={move1}, Player2={move2}, Winner={winner}")

    print(f"Final Score -> Player1: {score1}, Player2: {score2}")
    print(f"Player1 Win Rate: {score1/num_games*100:.2f}%")
    print(f"Player2 Win Rate: {score2/num_games*100:.2f}%\n")
    return score1, score2

# Example bots


def quincy(prev_play, history=[]):
    return "R"  # Always Rock


def basil(prev_play, history=[]):
    return "P"  # Always Paper


def reverend(prev_play, history=[]):
    return "S"  # Always Scissors


def crepe(prev_play, history=[]):
    history.append(prev_play) if prev_play else None
    if not history:
        return "R"
    return ["R", "P", "S"][len(history) % 3]
