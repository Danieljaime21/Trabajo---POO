class Persona:
    def __init__(self, nombre):
        self.nombre = nombre.strip()

    
    def get_nombre(self):
        return self.nombre

    def set_nombre(self, nuevo_nombre):
        self.nombre = str(nuevo_nombre).strip()


class Miembro(Persona):
    def __init__(self, nombre, id_miembro):
        super().__init__(nombre)
        self.id_miembro = str(id_miembro).strip()
        self.libros_prestados = [] 

    def get_id_miembro(self):
        return self.id_miembro

    def get_libros_prestados(self):
        return list(self.libros_prestados)

    def agregar_prestamo(self, isbn):
        if isbn not in self.libros_prestados:
            self.libros_prestados.append(isbn)

    def remover_prestamo(self, isbn):
        if isbn in self.libros_prestados:
            self.libros_prestados.remove(isbn)


class Libro:
    def __init__(self, titulo, autor, isbn):
        self.titulo = titulo.strip()
        self.autor = autor.strip()
        self.isbn = str(isbn).strip()
        self.disponible = True
        self.prestado_a = None  

    def get_titulo(self):
        return self.titulo

    def set_titulo(self, nuevo_titulo):
        self.titulo = str(nuevo_titulo).strip()

    def get_autor(self):
        return self.autor

    def set_autor(self, nuevo_autor):
        self.autor = str(nuevo_autor).strip()

    def get_isbn(self):
        return self.isbn

    def esta_disponible(self):
        return self.disponible

    def get_prestado_a(self):
        return self.prestado_a

    def marcar_prestado(self, id_miembro):
        self.disponible = False
        self.prestado_a = id_miembro

    def marcar_disponible(self):
        self.disponible = True
        self.prestado_a = None


class Prestamo:
    def __init__(self, isbn, id_miembro):
        self.isbn = str(isbn).strip()
        self.id_miembro = str(id_miembro).strip()


class Biblioteca:
    def __init__(self):
        self.libros = {}     
        self.miembros = {}   
        self.prestamos = {}   

    # --- Libros ---
    def registrar_libro(self, titulo, autor, isbn):
        isbn = str(isbn).strip()
        if not isbn or isbn in self.libros:
            return False
        self.libros[isbn] = Libro(titulo, autor, isbn)
        return True

    def buscar_libro(self, isbn):
        return self.libros.get(str(isbn).strip())

    # --- Miembros ---
    def registrar_miembro(self, nombre, id_miembro):
        id_miembro = str(id_miembro).strip()
        if not id_miembro or id_miembro in self.miembros:
            return False
        self.miembros[id_miembro] = Miembro(nombre, id_miembro)
        return True

    def buscar_miembro(self, id_miembro):
        return self.miembros.get(str(id_miembro).strip())

    # --- Préstamos ---
    def prestar_libro(self, isbn, id_miembro):
        isbn = str(isbn).strip()
        id_miembro = str(id_miembro).strip()

        libro = self.buscar_libro(isbn)
        if not libro:
            return "El libro no existe."

        miembro = self.buscar_miembro(id_miembro)
        if not miembro:
            return "El miembro no existe."

        if not libro.esta_disponible():
            return "El libro no está disponible."

        # Registrar préstamo
        libro.marcar_prestado(miembro.get_id_miembro())
        miembro.agregar_prestamo(libro.get_isbn())
        self.prestamos[isbn] = Prestamo(isbn, miembro.get_id_miembro())
        return "Préstamo realizado con éxito."

    def devolver_libro(self, isbn):
        isbn = str(isbn).strip()
        libro = self.buscar_libro(isbn)
        if not libro:
            return "El libro no existe."
        if libro.esta_disponible():
            return "El libro ya está disponible (no había préstamo activo)."

        id_miembro = libro.get_prestado_a()
        miembro = self.buscar_miembro(id_miembro) if id_miembro else None

        # Liberar préstamo
        libro.marcar_disponible()
        if miembro:
            miembro.remover_prestamo(isbn)
        if isbn in self.prestamos:
            del self.prestamos[isbn]

        return "Devolución registrada con éxito."

    # --- Consultas ---
    def estado_libros(self):
        filas = []
        for libro in self.libros.values():
            if libro.esta_disponible():
                filas.append("[DISPONIBLE] {} — {} (ISBN {})".format(libro.get_titulo(), libro.get_autor(), libro.get_isbn()))
            else:
                filas.append("[PRESTADO a {}] {} — {} (ISBN {})".format(
                    libro.get_prestado_a(), libro.get_titulo(), libro.get_autor(), libro.get_isbn()
                ))
        return filas

    def estado_miembros(self):
        filas = []
        for m in self.miembros.values():
            if m.get_libros_prestados():
                lista = ", ".join(m.get_libros_prestados())
                filas.append("{} — {}: libros prestados -> {}".format(m.get_id_miembro(), m.get_nombre(), lista))
            else:
                filas.append("{} — {}: sin préstamos activos".format(m.get_id_miembro(), m.get_nombre()))
        return filas


def _input_no_vacio(msj):
    s = input(msj).strip()
    while not s:
        print("Por favor, no dejar vacío.")
        s = input(msj).strip()
    return s

# ================== MENU ==================
def ejecutar_menu():
    bib = Biblioteca()
    opciones = {
        "1": "Registrar libro",
        "2": "Registrar miembro",
        "3": "Prestar libro",
        "4": "Devolver libro",
        "5": "Listar libros",
        "6": "Listar miembros",
        "7": "Buscar libro por ISBN",
        "8": "Buscar miembro por ID",
        "9": "Salir"
    }

    while True:
        print("\n=== Sistema de Gestión de Biblioteca ===")
        for k, v in opciones.items():
            print("{}. {}".format(k, v))

        eleccion = input("Elegí una opción: ").strip()

        if eleccion == "1":
            titulo = _input_no_vacio("Título: ")
            autor  = _input_no_vacio("Autor: ")
            isbn   = _input_no_vacio("ISBN: ")
            ok = bib.registrar_libro(titulo, autor, isbn)
            print("Libro registrado." if ok else "No se pudo registrar (ISBN duplicado o inválido).")

        elif eleccion == "2":
            nombre = _input_no_vacio("Nombre y apellido: ")
            id_m   = _input_no_vacio("ID de miembro: ")
            ok = bib.registrar_miembro(nombre, id_m)
            print("Miembro registrado." if ok else "No se pudo registrar (ID duplicado o inválido).")

        elif eleccion == "3":
            isbn = _input_no_vacio("ISBN del libro: ")
            id_m = _input_no_vacio("ID del miembro: ")
            print(bib.prestar_libro(isbn, id_m))

        elif eleccion == "4":
            isbn = _input_no_vacio("ISBN del libro a devolver: ")
            print(bib.devolver_libro(isbn))

        elif eleccion == "5":
            filas = bib.estado_libros()
            if not filas:
                print("No hay libros registrados.")
            else:
                print("\n-- Estado de libros --")
                for f in filas:
                    print("·", f)

        elif eleccion == "6":
            filas = bib.estado_miembros()
            if not filas:
                print("No hay miembros registrados.")
            else:
                print("\n-- Estado de miembros --")
                for f in filas:
                    print("·", f)

        elif eleccion == "7":
            isbn = _input_no_vacio("ISBN a buscar: ")
            libro = bib.buscar_libro(isbn)
            if not libro:
                print("No existe un libro con ese ISBN.")
            else:
                estado = "DISPONIBLE" if libro.esta_disponible() else "PRESTADO a {}".format(libro.get_prestado_a())
                print("{} — {} (ISBN {}) :: {}".format(libro.get_titulo(), libro.get_autor(), libro.get_isbn(), estado))

        elif eleccion == "8":
            id_m = _input_no_vacio("ID de miembro a buscar: ")
            m = bib.buscar_miembro(id_m)
            if not m:
                print("No existe un miembro con ese ID.")
            else:
                if m.get_libros_prestados():
                    lista = ", ".join(m.get_libros_prestados())
                    print("{} — {}: libros prestados -> {}".format(m.get_id_miembro(), m.get_nombre(), lista))
                else:
                    print("{} — {}: sin préstamos activos".format(m.get_id_miembro(), m.get_nombre()))

        elif eleccion == "9":
            print("¡Chau!")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    ejecutar_menu()
