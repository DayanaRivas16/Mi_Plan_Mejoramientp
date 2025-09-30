("♡ SISTEMA DE PRÉSTAMO DE PELÍCULAS DE DISNEY ♡")


# Clase Pelicula
class Pelicula:
    def __init__(self, titulo):#sirve para inicializar un objeto cuando se crea.
        # Guarda el nombre de la película
        self.titulo = titulo
        # Indica si la película está disponible para prestar
        self.disponible = True

    def prestar(self):
        # Intenta prestar la película
        if self.disponible:  # Si está disponible
            self.disponible = False  # Ahora ya no está disponible
            return True  # Devuelve True indicando que se pudo prestar
        else:
            return False  # Devuelve False si no se puede prestar

    def devolver(self):
        # Devuelve la película, la marca como disponible
        self.disponible = True

# Clase Usuario
class Usuario:
    def __init__(self, nombre): #sirve para inicializar un objeto cuando se crea.
        # Guarda el nombre del usuario
        self.nombre = nombre
        # Lista para guardar las películas que el usuario tiene prestadas
        self.peliculas_prestadas = []

    def tomar_pelicula(self, pelicula):
        # Método para que el usuario tome prestada una película
        if pelicula.prestar():  # Si la película se puede prestar
            self.peliculas_prestadas.append(pelicula)  # Se agrega a su lista
            print(f"{self.nombre} ha tomado prestada '{pelicula.titulo}'")  # Mensaje
        else:
            # Si no está disponible, muestra mensaje de error
            print(f"Lo siento, '{pelicula.titulo}' no está disponible")

    def devolver_pelicula(self, pelicula):
        # Método para que el usuario devuelva una película
        if pelicula in self.peliculas_prestadas:  # Si la tiene prestada
            pelicula.devolver()  # La devuelve
            self.peliculas_prestadas.remove(pelicula)  # La quita de su lista
            print(f"{self.nombre} ha devuelto '{pelicula.titulo}'")  # Mensaje

# Lista de películas
peliculas = [
    Pelicula("La Princesa y el Sapo"),  # Crea película 1
    Pelicula("Rapunzel"),               # Crea película 2
    Pelicula("Frozen")                  # Crea película 3
]

# Lista de usuarios (vacía al inicio)
usuarios = []

# Mensaje de bienvenida
print("♡ BIENVENIDOS A MI SISTEMA DE PRÉSTAMO DE PELÍCULAS DE DISNEY ♡")

# Bucle principal
while True:
    print("Las películas disponibles son:")
    # Muestra todas las películas con su estado
    for i, pelicula in enumerate(peliculas):
        estado = "Disponible" if pelicula.disponible else "No disponible"
        print(f"{i+1}. {pelicula.titulo} ({estado})")

    # Pide al usuario que elija una película o salga
    opcion = input("Aqui ingresa el número de la película que quieres o '0' para salir: ")

    if opcion == "0":  # Sale del programa
        break
    elif opcion.isdigit() and 1 <= int(opcion) <= len(peliculas):
        # Convierte la opción a número y selecciona la película
        index = int(opcion) - 1
        pelicula_seleccionada = peliculas[index]

        # Pide el nombre del usuario
        nombre_usuario = input("Nombre del usuario: ")
        # Busca si el usuario ya existe
        usuario = next((u for u in usuarios if u.nombre == nombre_usuario), None)
        if not usuario:  # Si no existe, lo crea
            usuario = Usuario(nombre_usuario)
            usuarios.append(usuario)

        # Intenta prestar la película al usuario
        usuario.tomar_pelicula(pelicula_seleccionada)

    else:
        # Mensaje si el usuario ingresó una opción inválida
        print("Opción inválida, intenta de nuevo.")

# Final del programa: muestra un resumen de los préstamos
print("♡ Resumen de préstamos ♡")
for usuario in usuarios:
    if usuario.peliculas_prestadas:
        # Muestra todas las películas que tiene prestadas cada usuario
        peliculas_usuario = ", ".join([p.titulo for p in usuario.peliculas_prestadas])
        print(f"{usuario.nombre} tiene prestada(s): {peliculas_usuario}")
    else:
        # Si no tiene películas prestadas
        print(f"{usuario.nombre} no tiene películas prestadas")
