from modelos.visitante import Visitante

class VisitaServicio:
    """ Gestiona la lógica de negocio y el almacenamiento en memoria (CRUD). """
    def __init__(self):
        # Lista privada que actúa como base de datos temporal
        self.__lista_visitantes = []

    def registrar(self, cedula, nombre, motivo):
        """ Crea un objeto Visitante y lo añade a la lista. """
        nuevo = Visitante(cedula, nombre, motivo)
        self.__lista_visitantes.append(nuevo)
        return True

    def eliminar(self, cedula):
        """ Filtra la lista para remover al visitante por su cédula. """
        # Se crea una nueva lista excluyendo al que coincide con la cédula
        self.__lista_visitantes = [v for v in self.__lista_visitantes if v.cedula != cedula]
        return True

    def listar_todos(self):
        """ Retorna la lista completa de objetos registrados. """
        return self.__lista_visitantes