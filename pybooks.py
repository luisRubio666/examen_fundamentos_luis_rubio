productos = {
    '8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
    '2175HD': ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
    'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
    'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
    'GF75HD': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
    '123FHD': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
    '342FHD': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
    'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'],

 }

stock= {
    '8475HD': [387990,10],
    '2175HD': [327990,4], 
    'JjfFHD': [424990,1],
    'fgdxFHD': [664990,21], 
    '123FHD': [290890,32], 
    '342FHD': [444990,7],
    'GF75HD': [749990,2], 
    'UWU131HD': [349990,1], 
    'FS1230HD': [249990,0], 
 }

def stock_marca(marca):
    for marca in stock:
        marca[1]


def busqueda_precio(p_min, p_max):
    if precio_minimo >= p_min or precio_maximo <= p_max:
        for datos in productos:
            print("Los notebooks entre los precios consultados son: ")
            print(f"{datos[0]}--{datos[1]}")

def actualizar_precio(modelo, p):
    pass


def menu_principal():
    print("*** MENU PRINCIPAL ***")
    print("1. Stock marca.")
    print("2. Búsqueda por precio.")
    print("3. Actualizar precio.")
    print("4. Salir.")



while True:
    menu_principal()
    try:
        opcion = int(input("Seleccione una opcion del menu: "))
    except ValueError:
        print("Error dato invalido, Debe ingresar valores enteros!! "
            "Intente nuevamente: ")
        continue

    if opcion == 1:
        marca = input("ingrese la marca para conocer su stock: ").lower()
        stock_marca(marca)

    elif opcion == 2:
        while True:
            try:
                precio_minimo = int(input("ingrese el precio minimo: "))
            except ValueError:
                print("Debe ingresar valores enteros!!")
                continue
            try:
                precio_maximo = int(input("ingrese el precio maximo: "))
            except ValueError:
                print("Debe ingresar valores enteros!!")
                continue
            break

        busqueda_precio(precio_minimo, precio_maximo)

    elif opcion == 3:
        while True:
            modelo_ingresado = input("Ingrese el modelo: ")
            break
        while True:
            try:
                nuevo_precio = int("Ingrese le nuevo precio: ")
            except ValueError:
                print("Debe ingresar valores enteros!!")
                continue
            break

        actualizar_precio(modelo_ingresado, nuevo_precio)

    elif opcion == 4:
        print("Programa finalizado")
        break
    else:
        print("Debe seleccionar una opción válida!!, intente nuevamente: ")

