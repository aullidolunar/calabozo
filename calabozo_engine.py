import random
from sys import exit

class CalabozoEngine:
    # constructor
    def __init__(self, width, height):
        # never trust frontends
        if not isinstance(width, int) or not isinstance(height, int):
            raise AttributeError("calabozo_engine: Expected int values")

        if width <= 0:
            raise ValueError(f"calabozo_engine: Invalid width value: '{width}'. Expected > 0")

        if height <= 0:
            raise ValueError(f"calabozo_engine: Invalid height value: '{height}'. Expected > 0")

        if width * height <= 3:
            raise ValueError(f"calabozo_engine: Invalid width x height values: '{width * height}'. Expected > 3")

        # all good here
        self.__gem_map = {}
        self.__width = width
        self.__height = height

    def get_size(self):
        return (self.__width, self.__height)

    # place gems on map
    def add_gem(self, gem_kind, gem_count):
        if not isinstance(gem_kind, str):
            raise AttributeError(f"add_gem: gem_kind expected str. Got '{type(gem_kind).__name__}'")

        if not isinstance(gem_count, int):
            raise AttributeError(f"add_gem: gem_count expected int. Got '{type(gem_count).__name__}'")

        if gem_count <= 0:
            raise ValueError(f"add_gem: Invalid gem_count value: '{gem_count}'. Expected > 0")

        grid_size = self.__width * self.__height

        # check if we have space available
        grid_count = len(self.__gem_map)
        grid_space = grid_size - grid_count
        if gem_count > grid_space:
            raise ValueError(f"add_gem: Not enough space for {gem_kind}. Needs {gem_count}, map has {grid_space}.")

        # keep count of gem_kind placed
        placed = 0
        while placed < gem_count:
            coord = (random.randint(0, self.__width - 1), random.randint(0, self.__height - 1))
            # is coord already place?
            if coord not in self.__gem_map:
                # add it
                self.__gem_map[coord] = gem_kind
                placed += 1

    # return a dict with all game objects: maze size, keys and bombs
    def get_gems(self):
        return self.__gem_map.copy()

    # retrive gem at coord
    def get_gem_at(self, coord: tuple):
        return self.__gem_map.get(coord)

    # test for valid coordinate and translante "c2" -> (3, 2)
    def is_valid_coordinate(self, user_coord: str):
        coord_txt = user_coord.strip().lower()
        if len(coord_txt) < 2 or not coord_txt[0].isalpha() or not coord_txt[1:].isdigit():
            raise ValueError(f"is_valid_coordinate: wrong format: '{coord_txt}'. Must be letter+number (b2).")

         # 'a'=0, 'b'=1
        letter = coord_txt[0]
        col = ord(letter) - ord('a')
        # make zero-based index
        row = int(coord_txt[1:]) - 1

        # validate limits
        w = self.__width
        h = self.__height
        if not (0 <= col < w) or not (0 <= row < h):
            raise IndexError(f"is_valid_coordinate: '{coord_txt}' out of map bounds. Max allow '{chr(96 + w)}{h}'")

        # all good
        return (col, row)

if __name__ == "__main__":
    # the is silent engine code, not a self runnable script
    print("Hey, don't talk to me. I'm just a dumb engine.")
    exit(1)
