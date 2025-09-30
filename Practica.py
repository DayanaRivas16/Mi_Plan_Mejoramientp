"""print("LISTAS")
colores= ["azul", "morado", "rosa",]
print (colores [2])

animales=["Perro", "Gato", "Tortuga"]
animales.remove ("Gato")
print (animales)

materias=["biologia", "trigo", "castellano"]
materias.append("fisica")
print(materias)

amigas=["Lery", "Gabriela", "Valen"]
amigas.append ("Dani")
print(amigas)

mixta= ["Dayana", 15, True]
print(mixta)



numeros=[10, 20,30,40,50,60]
numeros .clear()
print(numeros)

colores=["azul", "verde", "rosa","amarillo"]
del colores [3]
print (colores)

frutas=["manzana", "banana", "naranja"]
print(frutas)
print(frutas[0])
print(frutas [2])

frutas
frutas [1]="pera"
print(frutas)

frutas.append ("uva")
print(frutas)

frutas.remove ("naranja")
print(frutas)
frutas .pop(0)
print(frutas)
 
colores=["rojo", "verde", "azul"]

print(colores [0], "y", colores[2] )

comidas=["pizza", "hamburguesa", "tacos", "ensalada"]
print(comidas[0], "y", comidas[3])

comidas[2]="sushi"
comidas[3]="pastel"
print(comidas)

comidas.insert(0,"pan")
print(comidas)

juegos=["mario", "zelda", "fortnite", "minecraft"]
print (juegos)
print(juegos [0])
print(juegos [3])

juegos [1]="Sonic"
juegos[2]="Among Us"
print(juegos)

juegos.append("roblox")
juegos.insert(0,"Pac-man")
print(juegos)

juegos.remove ("minecraft")
juegos.pop(0)
print(juegos)

frutas=["manzana", "fresa"]
verduras=["pepino", "zanahoria"]
alimentos= frutas+verduras
alimentos.append("uva")
print(alimentos)

mascotas=["perro", "gato","conejo", "hamster"]
print(mascotas)
print(mascotas[0])
print(mascotas[3])

mascotas [1]="loro"
mascotas [3]="pez"
print(mascotas)

mascotas.append("tortuga")
mascotas.insert(0,"conejo bebe")
print(mascotas)

mascotas.remove("perro")
mascotas .pop(0)
print(mascotas)

dulces=["chocolate","caramelo"]
frutas=["mora","pera"]
snacks=dulces+frutas
snacks.append("helado")
print(snacks)"""

"""print("TUPLAS")
nombres=("Dayana","Isabela", "Maria Jose", "Melany")
print(nombres[2])

apellidos=("Rivas","Pinta", "Figueroa","Velez","Rodriguez")
print(apellidos [1])

frutas=("mora","piña","mango")
print(frutas[0])

dias=("lunes","martes", "miercoles", "jueves","viernes" )
print(dias)
print(dias [0])
print(dias[4])

print("PRIMEROS TRES DIAS")
print(dias[0:2])
print("ULTIMOS DOS DIAS")
print(dias[3:])






print("DICCIONARIOS")
persona={"nombre": "Dayana", "edad":17, "ciudad":"palmira"}
print(persona["ciudad"])

persona["color"]="Rosado"
print(persona)
calificaciones={"Trigo":5, "castellano":3, "biologia":5}
calificaciones["castellano"]=5
print(calificaciones)"""
print("LISTAS")

"""frutas=["Mora", "Piña","Maracuya","limon","maranbola","fresa"]
print(frutas)
#Acceder elementos
print(frutas[0])
print(frutas[3])
print(frutas[5])

#modificar
frutas[1]="mango"
print(frutas)

#añadir
frutas.append("uva")
frutas.insert(5,"manzana")
print(frutas)

#eliminar
frutas.remove("uva")
frutas.pop(1)
print(frutas)

peliculas=["Avatar","Titanic","Frozen", "Inception"]
peliculas. remove ("Inception")
print(peliculas)
print (peliculas [0])
print(peliculas[-1])
peliculas[1]="Avengers"
peliculas[2]="Joker"

print(peliculas)
peliculas=["Avatar","Titanic","Frozen", "Inception"]
peliculas.append("Harry Potter")
peliculas.insert(0,"Star Wars")
print(peliculas)
peliculas.remove("Avatar")
peliculas.pop(0)
print(peliculas)
print(peliculas[0:3])

frutas=["Mnazana","Banana","Pera"]
bebidas=["Agua","Jugo", "Gaseosa"]
desayuno= frutas + bebidas
desayuno.append("Café")
print(desayuno)
print(desayuno[0])
print(desayuno[-1])

print("TUPLAS")
dias=("lunes", "martes","miercoles","jueves","viernes")
print(dias)

#acceder a elementos
print(dias[1])
print(dias[3])

#rangos
print(dias[0:3])
print(dias[0:5])
print(dias[2:4])
#combinar
dias_festivos=("Sabado", "Domingo")
todos= dias+ dias_festivos
print(todos)

persona = {"nombre": "Valen", "edad": 16, "ciudad": "Palmira", "Color fav": "rosa", "amiga favorita":"Dayana"}
print(persona)

#Acceder a valores
print(persona["edad"])
print(persona["ciudad"])
print(persona["Color fav"])
print(persona["nombre"])
print(persona["amiga favorita"])

#modificar
persona["ciudad"]=15
print(persona)
persona["nombre"]="Lery"
persona["Curso"]="Ingles"
print(persona )
persona["curso"]="castellano"
print(persona)
persona.pop("curso")

print(persona)
print("f-string")
nombre = "Valen"
materia = "edu.fisica"
nota = 4.2

print(f"la estudiante {nombre} saco una nota de {nota} en {materia}.")

nombre="Dayana"
edad= 17
mensaje=f"hola me llamo {nombre} y tengo {edad}"
print(mensaje)

contador = 1

while contador <= 5:  # El bucle seguirá mientras esto sea verdadero
    print(contador)
    contador += 1 """
    
class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    
    def comer(self):
        print(f"{self.nombre} está comiendo")

# Crear un objeto de la clase Perro
mi_perro = Perro("Bari", 3)  

# Llamar al método comer
mi_perro.comer()
