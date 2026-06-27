from calabozo_base_gem import CalabozoBaseGem
from sys import exit

class CalabazoKeyGem(CalabozoBaseGem):
    def __init__(self, gem_count: int):
        super().__init__("key", gem_count)

    def on_user_activate(self, backpack: dict):
        status_alive = True
        keys_left = backpack["keys_left"]
        user_keys = backpack["key"]
        backpack["keys_left"] = keys_left - 1
        msg = f"You found a key: you have {user_keys}, {backpack['keys_left']} left"

        if user_keys == 3:
            msg = "You found the last key. You win"
            status_alive = False

        return {
            "msg": msg,
            "notify_player": status_alive,
            "display_chr": "K"
        }

class CalabozoBombGem(CalabozoBaseGem):
    def __init__(self, gem_count: int):
        super().__init__("bomb", gem_count)

    def on_user_activate(self, backpack: dict):
        num_bombs = backpack["bomb"]
        bomb_str = "BOOM! " * num_bombs
        msg = f"{bomb_str}You found a bomb"
        status_alive = True
        # change this on desired
        if backpack["bomb"] == 2:
            msg = f"{bomb_str}You found the last bomb. You loose"
            status_alive = False

        return {
            "msg": msg,
            "notify_player": status_alive,
            "display_chr": "B"
        }

class CalabazoRatGem(CalabozoBaseGem):
    def __init__(self, gem_count: int):
        super().__init__("rat", gem_count)

    def on_user_activate(self, backpack: dict):
        msg = "A rat!"
        status_alive = True
        keys_left = backpack.get("keys_left", 0)
        user_keys = backpack.get("key", 0)
        # change this on desired
        if user_keys > 0:
            user_keys -= 1
            msg += " It stole one of your keys"

        if user_keys == 0 and keys_left == 0:
            msg += " . No more keys left. You loose"
            status_alive = False

        backpack["key"] = user_keys

        return {
            "msg": msg,
            "notify_player": status_alive,
            "display_chr": "R"
        }

class CalabozoWizardGem(CalabozoBaseGem):
    def __init__(self, gem_count: int):
        super().__init__("wizard", gem_count)

    def on_user_activate(self, backpack: dict):
        del backpack
        return {
            "msg": "You found a wizard. You win the game",
            "notify_player": False,
            "display_chr": "W"
        }

if __name__ == "__main__":
    print("Don't talk to me directly")
    exit(1)
