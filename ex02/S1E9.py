from abc import ABC, abstractmethod


class Character(ABC):
    """
    Abstract class for character.
    """
    @abstractmethod
    def __init__(self, first_name, is_alive=True):
        """
        Character constructor
        """
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """
        Method which  change health state of the character
        """
        pass


class Stark(Character):
    """
    Stark class whish inherits from Character and overrides die methods.
    """
    def __init__(self, first_name, is_alive=True):
        """
        Character Stark constructor
        """
        self.first_name = first_name
        self.is_alive = is_alive

    def die(self):
        """
        Overrided die methods, which change healt state to False
        """
        self.is_alive = False
