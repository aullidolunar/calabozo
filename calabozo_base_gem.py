from abc import abstractmethod, ABC
from sys import exit

class CalabozoBaseGem(ABC):
    def __init__(self, gem_kind, gem_count):
        # trust no one
        if not isinstance(gem_kind, str):
            raise RuntimeError(f"calabozo_base_gem: gem_kind expected type str. Got {type(gem_kind).__name__}")

        if not isinstance(gem_count, int):
            raise RuntimeError(f"calabozo_base_gem: gem_count expected type int. Got {type(gem_count).__name__}")

        self.__gem_kind = gem_kind
        self.__gem_count = gem_count

    def get_kind(self) -> str:
        return self.__gem_kind

    def get_count(self) -> int:
        return self.__gem_count

    @abstractmethod
    def on_user_activate(self, backpack):
        """ calabozo_gems.py defines each gem stuff """
        if not isinstance(backpack, dict):
            raise RuntimeError(f"on_user_activate: backpack expected type dict. Got {type(backpack).__name__}")
        pass

if __name__ == "__main__":
    print("Don't talk to me directly")
    exit(1)
