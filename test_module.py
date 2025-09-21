from RPS import player
from RPS_game import play, quincy, basil, reverend, crepe


def main():
    bots = [
        (quincy, 600),
        (basil, 600),
        (reverend, 600),
        (crepe, 600)
    ]

    for bot, min_wins in bots:
        # Reset history
        if hasattr(player, "opponent_history"):
            player.opponent_history = []

        print(f"Testing against {bot.__name__}...")
        p1_score, p2_score = play(player, bot, 1000, verbose=False)

        # Assert minimum win rate
        assert p1_score >= min_wins, f"Failed against {bot.__name__}: win rate below 60%"
        print(
            f"Passed against {bot.__name__}: {p1_score}/1000 wins ({p1_score/10:.2f}%)\n")


if __name__ == "__main__":
    main()
