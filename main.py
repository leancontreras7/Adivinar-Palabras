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

        print("Bienvenido al Juego. Tenes 5 intentos para adivinar letras.\n Luego de eso deberas adivinar la palabra secreta.")
        letras_correctas = [] #Lista donde se van a agregar las letras correctas.
        while self.intentos < 5:

                self.intentos += 1

                intento_letra = input("Ingrese la letra: ").lower()

                if intento_letra in self.palabra_random:
                    if intento_letra not in letras_correctas:
                        letras_correctas.append(intento_letra)
                        print(f"La letra '{intento_letra}' está en la palabra secreta.")
                    else:
                        print(f"Ya adivinaste la letra '{intento_letra}' antes.")
                else:
                    print(f"La letra '{intento_letra}' no está en la palabra secreta.")


                progreso = ""
                for letra in self.palabra_random:
                    if letra in letras_correctas:
                        progreso += letra + " "
                    else:
                        progreso += "_ "

                print(f"Progreso: {progreso.strip()}")
                print(f"Letras adivinadas: {letras_correctas}\n")

                decision = input("¿Querés intentar adivinar la palabra completa? (s/n): ").lower()
                if decision == "s":
                    return self.adivinar_palabra()

        print("Ya usaste tus 5 intentos de letras.")
        return self.adivinar_palabra()

    def adivinar_palabra(self):

        intento_palabra = input("Ingrese la palabra a adivinar: ").lower()

        if intento_palabra == self.palabra_random:
            print("GANASTE!!!")
            return True
        else:
            print(f"GAME OVER, la palabra secreta era: {self.palabra_random}")
            return False

    def jugar(self):

        while True:
            self.intentos = 0
            self.palabra_random = random.choice(AdivinarPalabras.lista)
            resultado = self.adivinar_letra()

            if resultado:
                print("Muy bien! Ganaste")

            else:
                print("Game over")

            continuar = input("¿Queres jugar otra partida? s/n").lower()
            if continuar !="s":
                print("Gracias por jugar!")
                break



juego = AdivinarPalabras()

juego.jugar()
