from abc import ABC, abstractmethod


class Character(ABC):
    def __init__(self, name):
        # TODO
        pass

    @abstractmethod
    def attack(self):
        pass

    @abstractmethod
    def teammate(self):
        pass


class Warrior(Character):
    # TODO: attack() 回傳 40；teammate() 回傳 "Warrior : 暱稱"
    def attack(self):
        pass

    def teammate(self):
        pass


class Bowmen(Character):
    def attack(self):
        pass

    def teammate(self):
        pass


class Magician(Character):
    def attack(self):
        pass

    def teammate(self):
        pass


class Thief(Character):
    def attack(self):
        pass

    def teammate(self):
        pass


class Pirate(Character):
    def attack(self):
        pass

    def teammate(self):
        pass


class Team:
    def __init__(self, members=None):
        # TODO
        pass

    def add(self, member):
        # TODO
        pass

    def attack(self):
        # TODO
        pass

    def teammate(self):
        # TODO
        pass


def rank_text(teams):
    # TODO
    pass


def print_rank(teams):
    # TODO
    pass
