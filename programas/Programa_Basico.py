print("♡BIENVENIDO A POSTRES DAYA♡") 

# use tupla con el menú
menu = ("brownie", "helado de chocolate", "galleta de fresa", "pastel de tres leches", "muffins")  # Aquí guardo los postres que se venden

# use diccionario con precios
precios = {"brownie": 3000, "helado de chocolate": 2500, "galleta de fresa": 2000, "pastel de tres leches": 5000, "muffins.": 2500}  # Aquí guardo el precio de cada postre

# use  lista para guardar pedidos
pedidos = []  # aquí se van como guardando los postres que el cliente pida

total = 0      # aquí guardo la plata que va sumando el cliente
opcion = "si"  # empiezo con "si" para que el ciclo empiece 

# Mientras el cliente quiera seguir pidiendo
while opcion == "si":
    print("♡MENU DE POSTRES♡:")  # el menú
    print("1.♡ Brownie - $3000")
    print("2.♡ Helado de chocolate - $2500")
    print("3.♡ Galleta de fresa - $2000")
    print("4.♡ Pastel de tres leches - $5000")
    print("5.♡ Muffins - $2500")
 
    # Pide al cliente que elija un número del 1 al 5
    eleccion = int(input("elige el número del postre: "))

    if eleccion == 1:  # Si elige 1
        pedidos.append("brownie")  # Se guarda el brownie en la lista
        total += 3000              # Suma el precio
    elif eleccion == 2:  # Si elige 2
        pedidos.append("helado de Chocolate")   # Se guarda el helado de chocolate
        total += 2500              # Suma el precio
    elif eleccion == 3:  # Si elige 3
        pedidos.append("galleta de fresa")  # Se guarda la galleta de fresa
        total += 2000              # Suma el precio
    elif eleccion == 4:  # Si elige 4
        pedidos.append("pastel de tres leches")  # Se guarda el pastel de tres leches
        total += 5000              # Suma el precio
    elif eleccion == 5:  # Si elige 5
        pedidos.append("muffins")  # Se guarda el muffins
        total += 2000              # Suma el precio
    else:
        print("La opción no es válida")  # Si escribe algo que no está en el menú

    # Se pregunta si quiere seguir pidiendo
    opcion = input("¿Quieres pedir otro postre? (si/no): ").lower()

# Cuando ya no quiere más postres
print("♡TU PEDIDO FINAL ES♡:")
for p in pedidos:   # recorre lo que quedó en la lista de pedidos
    print("♡", p)   # muestra cada postre con un corazoncito
print(f"♡Total a pagar: ${total}♡")  # muestra el total 
