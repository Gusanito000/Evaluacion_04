# Sistema de Gestión de Libros de Biblioteca

libros = []

# === FUNCIONES DE INTERFAZ DE USUARIO ===
def mostrar_menu():
    """Muestra el menú principal en pantalla."""
    print("\n" + "=" * 37)
    print("MENÚ PRINCIPAL".center(37))
    print("=" * 37)
    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Eliminar libro")
    print("4. Actualizar disponibilidad")
    print("5. Mostrar libros")
    print("6. Salir")
    print("=" * 37)

# === LECTOR DE OPCIÓN === 
def leer_opcion():
    """Lee y valida la opción del usuario."""
    while True:
        try:
            opcion = int(input("\nIngrese una opción (1-6): "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Error: Ingrese un número entre 1 y 6.")
        except ValueError:
            print("Error: Ingrese un número válido.")

# === FUNCIONES DE VALIDACIÓN ===
def validar_titulo(titulo):
    """Valida que el título no esté vacío ni sea solo espacios."""
    return titulo.strip() != ""

def validar_copias(copias_str):
    """Valida que las copias sean un entero >= 0."""
    try:
        copias = int(copias_str)
        return copias >= 0, copias
    except ValueError:
        return False, None

def validar_prestamo(prestamo_str):
    """Valida que el préstamo sea un entero > 0."""
    try:
        prestamo = int(prestamo_str)
        return prestamo > 0, prestamo
    except ValueError:
        return False, None

# === FUNCIONES DE GESTIÓN DE LIBROS ===
def agregar_libro(lista):
    """Agrega un nuevo libro a la lista con validación de datos."""
    titulo = input("Ingrese el título del libro: ").strip()
    if not validar_titulo(titulo):
        print("Error: El título no puede estar vacío ni ser solo espacios en blanco.")
        return
    
    while True:
        copias_valido, copias = validar_copias(input("Ingrese cantidad de copias: "))
        if copias_valido:
            break
        print("Error: Las copias deben ser un número entero mayor o igual que cero.")
    
    while True:
        prestamo_valido, prestamo = validar_prestamo(input("Ingrese período de préstamo (días): "))
        if prestamo_valido:
            break
        print("Error: El período de préstamo debe ser un número entero mayor que cero.")
    
    libro = {
        "titulo": titulo,
        "copias": copias,
        "prestamo": prestamo,
        "disponible": False
    }
    lista.append(libro)
    print(f"Libro '{titulo}' agregado correctamente.")

def buscar_libro(lista, titulo):
    """Busca un libro por título y retorna su posición o -1 si no existe."""
    for i in range(len(lista)):
        if lista[i]["titulo"] == titulo:
            return i
    return -1

def mostrar_detalles_libro(libro, posicion):
    """Muestra los detalles formateados de un libro encontrado."""
    estado = "Sí" if libro["disponible"] else "No"
    print(f"\n--- Libro encontrado (posición {posicion}) ---")
    print(f"Título: {libro['titulo']}")
    print(f"Copias: {libro['copias']}")
    print(f"Préstamo: {libro['prestamo']} días")
    print(f"Disponible: {estado}")

def eliminar_libro(lista):
    """Elimina un libro de la lista por su título."""
    titulo = input("Ingrese el título del libro a eliminar: ")
    posicion = buscar_libro(lista, titulo)
    
    if posicion != -1:
        lista.pop(posicion)
        print(f"Libro '{titulo}' eliminado correctamente.")
    else:
        print(f"El libro '{titulo}' no se encuentra registrado.")

def actualizar_disponibilidad(lista):
    """Actualiza el estado disponible basándose en la cantidad de copias."""
    for libro in lista:
        libro["disponible"] = libro["copias"] >= 1

def mostrar_libros(lista):
    """Muestra todos los libros registrados con su información completa."""
    actualizar_disponibilidad(lista)
    
    if len(lista) == 0:
        print("\nNo hay libros registrados.")
        return
    
    print("\n" + "=" * 50)
    print("LISTA DE LIBROS".center(50))
    print("=" * 50)
    
    for i, libro in enumerate(lista, 1):
        estado = "DISPONIBLE" if libro["disponible"] else "SIN COPIAS"
        print(f"\n{i}. {libro['titulo']}")
        print(f"   Copias: {libro['copias']} | Préstamo: {libro['prestamo']} días")
        print(f"   Estado: {estado}")
    
    print("\n" + "=" * 50)

# === FUNCIÓN PRINCIPAL ===
def main():
    """Controla el flujo principal del programa y distribuye las operaciones."""
    while True:
        mostrar_menu()
        opcion = leer_opcion()
        
        if opcion == 1:
            agregar_libro(libros)
        elif opcion == 2:
            titulo = input("Ingrese el título a buscar: ")
            posicion = buscar_libro(libros, titulo)
            if posicion != -1:
                mostrar_detalles_libro(libros[posicion], posicion)
            else:
                print(f"El libro '{titulo}' no se encuentra registrado.")
        elif opcion == 3:
            eliminar_libro(libros)
        elif opcion == 4:
            actualizar_disponibilidad(libros)
            print("Disponibilidad actualizada.")
        elif opcion == 5:
            mostrar_libros(libros)
        elif opcion == 6:
            print("\nGracias por usar el sistema. ¡Vuelva pronto!")
            break

if __name__ == "__main__":
    main()