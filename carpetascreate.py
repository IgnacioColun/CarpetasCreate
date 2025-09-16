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
        json.dump(favoritos,f,indent=4)
        
def crear_carpeta(ruta, nombre):
    try:
        path = os.path.join(ruta, nombre)
        os.makedirs(path, exist_ok=True)
        print("Carpeta creada: {path}")
    except Exception as e:
        print("Error al crear la carpeta: {e}")
        
def crear_multiples(ruta, nombres):
    for nombre in nombres:
        crear_carpeta(ruta, nombre.strip())

def mostrar_favoritos(favoritos):
    if not favoritos:
        print("No tienes rutas favoritas aun")
    else:
        print("Rutas Favoritas: ")
        for i, ruta in enumerate(favoritos, 1):
            print("{1}.{ruta}")
            
def main():
    favoritos = cargar_favoritos()
    print("CarpetasCreate - Gestor de Carpetas")
    
    while True:
        print("Opciones:")
        print("1. Crear una Carpeta")
        print("2. Crear Multiples carpetas")
        print("3. Ver rutas favoritas")
        print("4. Agregar rutas favoritas")
        print("5. Salir")
        opcion = input("Selecciona una opcion: ")
        
        if opcion == "1":
            ruta = input("Ruta destino: ")
            nombre = input("Nombre de la carpeta: ")
            crear_carpeta(ruta, nombre)
        
        elif opcion == "2":
            ruta = input("Ruta destino: ")
            nombres = input("Nombres separados por coma: ").split(",")
            crear_multiples(ruta, nombres)
        
        elif opcion == "3":
            mostrar_favoritos(favoritos)
        
        elif opcion == "4":
            nueva = input("Escribe la ruta que quieres guardar como favorita: ")
            if nueva and nueva not in favoritos:
                favoritos.append(nueva)
                guardar_favoritos(favoritos)
                print("Ruta guardada en favoritos")
            else:
                print("Ruta invalida o ya existe en favoritos")
                
        elif opcion == "5":
            print("Cerrando...")
            break
        
        else:
            print("Opcion invalida, intente otra vez...")
            
if __name__ == "__main__":
    main()

