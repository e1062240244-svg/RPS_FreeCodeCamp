from RPS import player
from RPS_game import play, quincy, basil, reverend, crepe

# Play 1000 games against each opponent
for bot in [quincy, basil, reverend, crepe]:
    # Reset history if needed
    if hasattr(player, "opponent_history"):
        player.opponent_history = []

    print(f"Playing against {bot.__name__}...")
    play(player, bot, 1000, verbose=False)
