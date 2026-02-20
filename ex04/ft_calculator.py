class calculator:
    """
    Calculator class for calculate two vectors
    """
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        """
        Multiply vectors
        """
        res = 0
        for i in range(len(V1)):
            res += V1[i] * V2[i]
        print(f"Dot product is : {res}")

    def add_vec(V1: list[float], V2: list[float]) -> None:
        """
        Add vectors
        """
        res = []
        for i in range(len(V1)):
            res.append(float(V1[i] + V2[i]))
        print(f"Add Vector is : {res}")

    def sous_vec(V1: list[float], V2: list[float]) -> None:
        """
        Substract vectors
        """
        res = []
        for i in range(len(V1)):
            res.append(float(V1[i] - V2[i]))
        print(f"Sous Vector is : {res}")
