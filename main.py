import random
class AdivinarPalabras:
    """
    Clase que agrupa los atributos y metodos de un juego interactivo para adivinar palabras

    """

    # Lista de palabras posibles para adivinar.
    lista = ["juego", "futbol", "caramelo", "argentina", "continuar", "computadora", "estructura", "mesa",
             "incognito", "recompensa", "mariposa", "castillo", "caracol", "miercoles", "intentar"]


    def __init__(self):
        #Metodo Constructor de la clase
        self.intentos = 0
        self.palabra_random = random.choice(AdivinarPalabras.lista)


    def adivinar_letra(self):

        print("Bienvenido al Juego. Tenes 10 intentos para adivinar letras.\n Luego de eso deberas adivinar la palabra secreta.")
        letras_correctas = [] #Lista donde se van a agregar las letras correctas.
        while self.intentos < 5:

                self.intentos += 1

                intento_letra = input("Ingrese la letra: ").lower()

                if intento_letra in self.palabra_random:
                    letras_correctas.append(intento_letra) #Agregamos las letras que esten dentro de la palabra secreta.
                    print(f"La letra {intento_letra} esta en la palabra secreta")
                    print(f"PISTA: La palabra secreta tiene {len(self.palabra_random)} letras ")
                    print(f"Letras adivinadas: {letras_correctas}")
                else:
                    print(f"La letra {intento_letra} no esta en la palabra secreta")

    def adivinar_palabra(self):

        intento_palabra = input("Ingrese la palabra a adivinar: ").lower()

        if intento_palabra == self.palabra_random:
            print("GANASTE!!!")

        else:
            print("GAME OVER")


    def jugar(self):

        while True:
            self.adivinar_letra()
            self.adivinar_palabra()
            continuar = input("¿Queres jugar otra partida? s/n").lower()
            if continuar !="s":
                print("Gracias por jugar!")
                break
            self.intentos = 0
            self.palabra_random = random.choice(AdivinarPalabras.lista)


juego = AdivinarPalabras()

juego.jugar()
