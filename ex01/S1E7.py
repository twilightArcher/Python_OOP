from S1E9 import Character


class Baratheon(Character):
    """
    A Baratheon class that inherit from Character
    """
    def __init__(self, first_name, is_alive=True):
        """
        Init Baratheon
        """
        super().__init__(first_name, is_alive)
        self.family_name = "Baratheon"
        self.eyes = "brown"
        self.hairs = "darc"

    def die(self):
        """
        Baratheon die method
        """
        self.is_alive = False

    def __str__(self) -> str:
        """
        Return representation string of object
        """
        return f'Vector: ({self.family_name}, {self.eyes}, {self.hairs})'

    def __repr__(self) -> str:
        """
        Return representation string of object
        """
        return self.__str__()


class Lannister(Character):
    """
    A Lannister class that inherit from Character
    """
    def __init__(self, first_name, is_alive=True):
        """
        Init Lannister
        """
        super().__init__(first_name, is_alive)
        self.family_name = "Lannister"
        self.eyes = "blue"
        self.hairs = "light"

    def die(self):
        """
        Lannister die method
        """
        self.is_alive = False

    @classmethod
    def create_lannister(cls, first_name, is_alive):
        """
        Class method for create Lannister
        """
        instance = cls(first_name)
        instance.is_alive = is_alive
        return instance

    def __str__(self) -> str:
        """
        Return representation string of object
        """
        return f'Vector: ({self.family_name}, {self.eyes}, {self.hairs})'

    def __repr__(self) -> str:
        """
        Return representation string of object
        """
        return self.__str__()
