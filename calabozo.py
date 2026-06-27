from calabozo_gems import CalabazoKeyGem, CalabozoBombGem, CalabazoRatGem, CalabozoWizardGem
import traceback
from calabozo_ui import CalabozoUI
from typing import cast
from sys import exit

def create_game():
    # create 3x4 dotted grid
    game = CalabozoUI(3, 4)
    # add gems classes such keys, bombs, rats, zombies, but remember:
    # keep the amount of gems <= grid size
    game.add_gems([
        CalabozoWizardGem(1),
        CalabazoKeyGem(3),
        CalabozoBombGem(2),
        CalabazoRatGem(2)
    ])

    return game

def run_game(game: CalabozoUI):
    # set status playing
    game.start()

    # start game loop
    user_rounds = 1
    while (True):
        try:
            # ask for a coordinate
            user_coord = input("\nInput a coordinate. Ej. [a1]: ").strip().lower()
            gem_coord = game.gem_lookup(user_coord)

            # see what is in the coordinate
            game_status: dict = game.get_response(gem_coord)
            # print status message
            print(f"\nStatus: {game_status.get('msg')}")
            # are we keep playing?
            if not game_status.get("notify_player"):
                break

            # increase attempts
            user_rounds += 1

        except RuntimeError:
            traceback.print_exc()
            exit(1)

        except (ValueError, IndexError) as e:
            print(e)
            print("Let's try again")

    print(f"Total attempts: {user_rounds}")
    print("Game over")
    # done with game
    game.stop()

if __name__ == "__main__":
    calabozo_game = create_game()

    # print welcome message
    print("We landed into a dungeon!")
    # explain mission and basic rules
    print("We must find 3 keys to escape. Keep in mind if you unlock a:")
    print("1. rat -> steals keys")
    print("2. bomb -> loose the turn")
    print("3. Wizard -> helps you win the game")
    print("4. Type a coordinate to unlock an object. Ej: a1\n")

    # let's
    run_game(calabozo_game)
