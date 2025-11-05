import random
class AdivinarPalabras:
    """
    Clase que agrupa los atributos y metodos de un juego interactivo para adivinar palabras

    """


    def __init__(self, jugador):
        #Metodo Constructor de la clase
        self.jugador = jugador

    def seleccionar_palabra(self):

        # Lista de palabras posibles para adivinar.
        lista = ["juego", "futbol", "caramelo", "argentina", "continuar", "computadora", "estructura", "mesa",
                 "incognito","recompensa", "mariposa", "castillo", "caracol", "miercoles", "intentar"]

        palabra_random = random.choice(palabras)