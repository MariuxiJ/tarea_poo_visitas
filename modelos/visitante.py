class Visitante:
    """ Clase que representa la entidad Visitante con sus atributos encapsulados. """
    def __init__(self, cedula, nombre, motivo):
        # Atributos privados (Encapsulamiento)
        self.__cedula = cedula
        self.__nombre = nombre
        self.__motivo = motivo

    # Métodos Getter para acceder a los datos de forma segura
    @property
    def cedula(self):
        return self.__cedula

    @property
    def nombre(self):
        return self.__nombre

    @property
    def motivo(self):
        return self.__motivo

    def __str__(self):
        return f"Visitante: {self.__nombre} (CI: {self.__cedula})"