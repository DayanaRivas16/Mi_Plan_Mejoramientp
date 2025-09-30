# la clase es carro
class carro:
    def __init__(self, marca, color):
        self.marca = marca
        self.color = color
        self.velocidad = 0  # la velocidad inicial es 0

    # elmetodo para acelerar
    def acelerar(self):
        self.velocidad += 10
        print(f"el carro {self.marca} {self.color} ahora va a {self.velocidad} km/h")

    # el metodo para frenar
    def frenar(self):
        if self.velocidad > 0:
            self.velocidad -= 10
            print(f"el carro {self.marca} {self.color} ahora va a {self.velocidad} km/h")
        else:
            print("el carro ya está quieto")

# PROGRAMA
mi_carro = carro("Toyota", "rosa")

while True:
    print("¿qué quieres hacer?")
    print("1. acelerar")
    print("2. frenar")
    print("3. salir")

    opcion = input("elige una opción: ")

    if opcion == "1":
        mi_carro.acelerar()
    elif opcion == "2":
        mi_carro.frenar()
    elif opcion == "3":
        print("el programa se ha terminado.")
        break
    else:
        print("la opción no es valida, intenta de nuevo.")
