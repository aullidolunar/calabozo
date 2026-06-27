from calabozo_base_gem import CalabozoBaseGem
from enum import Enum
from calabozo_engine import CalabozoEngine
from sys import exit
import subprocess
import platform

class calabozo_ui_status(Enum):
    STOP = 0
    PLAYING = 1
    PLAUSE = 2

class CalabozoUI:
    def __init__(self, width, height):
        # sanity check
        if not isinstance(width, int) or not isinstance(height, int):
            raise AttributeError("calabozo_ui: Expected int values")

        if width <= 0:
            raise ValueError(f"calabozo_ui: Invalid width value: '{width}'. Expected > 0")

        if height <= 0:
            raise ValueError(f"calabozo_ui: Invalid height value: '{height}'. Expected > 0")

        if width * height <= 3:
            raise ValueError(f"calabozo_ui: Invalid width x height values: '{width * height}'. Expected > 3")

        # all good here
        self.__game_obj = CalabozoEngine(width, height)
        self.__status = calabozo_ui_status.STOP.value # wait until gem_map is loaded
        self.__have_grid = False # allow non argument in show_ui_grid() once
        self.__backpack = {} # store here the gems that user finds
        self.__have_grid = False # we don't have a ui yet
        self.__gems = {} # keep the gem classes

    def add_gems(self, gem_list: list[CalabozoBaseGem]):
        for gem_obj in gem_list:
            # pass to the engine
            gem_kind = gem_obj.get_kind()
            gem_count = gem_obj.get_count()
            self.__game_obj.add_gem(gem_kind, gem_count)

            # save in our private allocator
            self.__gems[gem_kind] = gem_obj

            # add total keys into backpack
            if gem_kind == "key":
                self.__backpack.setdefault("keys_left", gem_count)

    def gem_lookup(self, coord):
         # sanity check
        if not isinstance(coord, str):
            raise AttributeError(f"gem_lookup: coord expected type str. Got '{type(coord).__name__}'")

        return self.__game_obj.is_valid_coordinate(coord)

    def __gem_handler(self, specs: dict):
        gem: str = specs["gem"]
        # get gem class
        gem_class = self.__gems.get(gem)
        # trust no one
        if gem_class is None:
            raise ValueError(f"gem_handler: no gem class for '{gem}'")

        (col, row) = specs["user_coord"]

        backpack: dict = specs["backpack"]
        backpack[gem] = backpack.get(gem, 0) + 1
        # see what the gem class has to say
        config = gem_class.on_user_activate(backpack)
        self.__ui_grid[row][col] = config.get("display_chr", "X")
        return { "msg": config["msg"], "notify_player": config["notify_player"] }

    def __gem_finder(self, user_coord):
        col, row = user_coord
        gem = self.__game_obj.get_gem_at(user_coord)
        if gem is not None:
            specs = {
                "user_coord": user_coord,
                "backpack": self.__backpack,
                "gem": gem
            }
            return self.__gem_handler(specs)

        # this could be also an empty space
        self.__ui_grid[row][col] = "X"
        return {
            "msg": "Empty box",
            "notify_player": True
        }

    def start(self):
        # never trust the frontend
        have_gems = len(self.__game_obj.get_gems())
        if have_gems == 0:
            raise ValueError("show_ui_grid: no gems on map")

        # trust no one: do we have keys?
        if self.__backpack.get("keys_left") is None:
            raise RuntimeError("Dude, where are the keys?")

        if self.__status == calabozo_ui_status.PLAYING.value:
            raise RuntimeError("You can't start playing twice at the same time")

        # create the ui dotted grid
        self.__create_ui_grid()
        # update interal status
        self.__status = calabozo_ui_status.PLAYING.value

    def stop(self):
        self.__status = calabozo_ui_status.STOP.value

    def __display_grid(self):
        width = len(self.__ui_grid[0])
        col_letters = "   " + " ".join(chr(65 + i) for i in range(width))
        print(col_letters)
        for i, fila in enumerate(self.__ui_grid):
            print(f"{i+1:<2} " + " ".join(fila))


    def __create_ui_grid(self):
        # get engine maze size
        grid_size = self.__game_obj.get_size()
        w = grid_size[0]
        h = grid_size[1]

        # make dotted grid
        self.__ui_grid = [["." for _ in range(w)] for _ in range(h)]

        # show the grid
        self.__display_grid()
        # allow once is done
        self.__have_grid = True

    def get_response(self, user_coord):
        # never trust the frontend
        if self.__status != calabozo_ui_status.PLAYING.value or not self.__have_grid:
            raise RuntimeError(f"update_ui: use first start() to begin the game. Current status: {calabozo_ui_status(self.__status).name}")

        if not isinstance(user_coord, tuple):
            raise RuntimeError(f"update_ui: expected a tuple type coordinate argument in method. Got '{type(user_coord).__name__}'")

        # The return dict of events
        status_events = {}

        self.__clean_screen()
        # test if coord has already open
        col, row = user_coord
        if self.__ui_grid[row][col] != '.':
            status_events["msg"] = f"Attention: ({chr(65+col)}, {row+1}) is already open"
            status_events["notify_player"] = True
        else:
            # show what's on the user coordinate
            status_events = self.__gem_finder(user_coord)

        # show grid with gems
        self.__display_grid()

        return status_events

    def __clean_screen(self):
        cmd = "cls" if platform.system() == "Windows" else "clear"
        subprocess.run(cmd, shell=True, check=False)

if __name__ == "__main__":
    print("Don't talk to me directly")
    exit(1)
