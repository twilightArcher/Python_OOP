class calculator:
    """
    Calculator class with differents methods
    """
    def __init__(self, vector):
        """
        Init calculator
        """
        self.vector = vector

    def __add__(self, object) -> None:
        """
        Add scalar to vector
        """
        for i in range(len(self.vector)):
            self.vector[i] += object
        print(self.vector)

    def __mul__(self, object) -> None:
        """
        Multiply the vector by a scalar
        """
        for i in range(len(self.vector)):
            self.vector[i] *= object
        print(self.vector)

    def __sub__(self, object) -> None:
        """
        Substract scalar to the vector
        """
        for i in range(len(self.vector)):
            self.vector[i] -= object
        print(self.vector)

    def __truediv__(self, object) -> None:
        """
        Divide the vector by a scalar
        """
        try:
            if object == 0:
                raise ZeroDivisionError("division by zero forbiden")
            for i in range(len(self.vector)):
                self.vector[i] /= object
            print(self.vector)
        except ZeroDivisionError as e:
            print(ZeroDivisionError.__name__ + ":", e)
