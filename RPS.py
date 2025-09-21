def player(prev_play, opponent_history=None):
    # Initialize persistent history
    if opponent_history is None:
        opponent_history = []

    if prev_play:
        opponent_history.append(prev_play)

    # Always play Paper first to beat Quincy
    if not opponent_history:
        return "P"

    # Predict Crepe cycle: R->P->S
    if len(opponent_history) >= 2:
        last = opponent_history[-1]
        second_last = opponent_history[-2]
        cycle = ["R", "P", "S"]
        try:
            idx1 = cycle.index(second_last)
            idx2 = cycle.index(last)
            if (idx1 + 1) % 3 == idx2:
                predicted_next = cycle[(idx2 + 1) % 3]
                counter = {"R": "P", "P": "S", "S": "R"}
                return counter[predicted_next]
        except ValueError:
            pass

    # Detect LastBot: copies your last move
    if len(opponent_history) >= 2 and opponent_history[-1] == opponent_history[-2]:
        # Play something different
        counter = {"R": "P", "P": "S", "S": "R"}
        return counter[opponent_history[-1]]

    # Frequency analysis fallback
    r_count = opponent_history.count("R")
    p_count = opponent_history.count("P")
    s_count = opponent_history.count("S")
    most_common = max(("R", r_count), ("P", p_count),
                      ("S", s_count), key=lambda x: x[1])
    predicted = most_common[0]

    counter = {"R": "P", "P": "S", "S": "R"}
    return counter[predicted]
