import os
import json

FAVORITOS_FILE = "favoritos.json"

def cargar_favoritos():
    if os.path.exists(FAVORITOS_FILE):
        with open(FAVORITOS_FILE, "r") as f:
            return json.load(f)
    return []

def guardar_favoritos(favoritos):
    with open(FAVORITOS_FILE, "w") as f:
        json.dump(favoritos, f, indent=4)

def obtener_escritorio():
    return os.path.join(os.path.expanduser("~"), "Desktop")

def crear_carpeta(ruta, nombre):
    try:
        if not os.path.exists(ruta):
            print(f"La ruta no existe: {ruta}")
            return
        path = os.path.join(ruta, nombre)
        os.makedirs(path, exist_ok=True)
        print(f"Carpeta creada: {path}")
    except Exception as e:
        print(f"Error al crear la carpeta: {e}")

def crear_multiples(ruta, nombres):
    for nombre in nombres:
        crear_carpeta(ruta, nombre.strip())

def mostrar_favoritos(favoritos):
    if not favoritos:
        print("No tienes rutas favoritas aún.")
    else:
        print("\nRutas favoritas:")
        for i, ruta in enumerate(favoritos, 1):
            print(f"{i}. {ruta}")

def main():
    favoritos = cargar_favoritos()
    print("CarpetasCreate - Gestor de Carpetas")

    while True:
        print("\nOpciones:")
        print("1. Crear una carpeta")
        print("2. Crear múltiples carpetas")
        print("3. Crear en el Escritorio")
        print("4. Ver rutas favoritas")
        print("5. Agregar ruta favorita")
        print("6. Salir")
        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            ruta = input("Ruta destino: ")
            nombre = input("Nombre de la carpeta: ")
            crear_carpeta(ruta, nombre)

        elif opcion == "2":
            ruta = input("Ruta destino: ")
            nombres = input("Nombres separados por coma: ").split(",")
            crear_multiples(ruta, nombres)

        elif opcion == "3":
            ruta = obtener_escritorio()
            print(f"Escritorio detectado en: {ruta}")
            nombre = input("Nombre de la carpeta: ")
            crear_carpeta(ruta, nombre)

        elif opcion == "4":
            mostrar_favoritos(favoritos)

        elif opcion == "5":
            nueva = input("Escribe la ruta que quieres guardar como favorita: ")
            if os.path.exists(nueva) and nueva not in favoritos:
                favoritos.append(nueva)
                guardar_favoritos(favoritos)
                print("Ruta guardada en favoritos")
            else:
                print("Ruta inválida o ya existe en favoritos")

        elif opcion == "6":
            print("Cerrando CarpetasCreate...")
            break

        else:
            print("Opción no válida, intenta otra vez.")

if __name__ == "__main__":
    main()