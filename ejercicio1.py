

def menu_opciones():
    print("===MENU PRINCIPAL===")
    print("1.agregar mascota")
    print("2.buscar mascota")
    print("3.eliminar mascota")
    print("4.actualizar estado")
    print("5.mostrar mascota")
    print("6.salir")

def leer_opciones():
    numero= 0
    while numero < 1 or numero >6:
        try:
            numero=int(input("escoge una opcion: "))
            if numero <1 or numero >6:
                print("tiene que ser un numero entre el 1 al 6")
        except ValueError:
            print("pon unn numero que sea entero")
    return numero

def agregar_mascota(mascota):
    if mascota

def buscar_mascota(mascota):
    nombre = input("nombre: ")
    if not confirmar_nombre(nombre):
        print("nombre incorrecto")
    return    