class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = str(nombre).strip()
        self.apellido = str(apellido).strip()

    def get_nombre(self):
        return self.nombre

    def set_nombre(self, nuevo_nombre):
        self.nombre = str(nuevo_nombre).strip()

    def get_apellido(self):
        return self.apellido

    def set_apellido(self, nuevo_apellido):
        self.apellido = str(nuevo_apellido).strip()


class Estudiante(Persona):
    def __init__(self, nombre, apellido, matricula, carrera):
        super().__init__(nombre, apellido)
        self.matricula = str(matricula).strip() 
        self.carrera = str(carrera).strip()
        self.cursos_inscriptos = []

    def get_matricula(self):
        return self.matricula

    def get_carrera(self):
        return self.carrera

    def set_carrera(self, nueva_carrera):
        self.carrera = str(nueva_carrera).strip()

    def get_cursos(self):
        return list(self.cursos_inscriptos)

    def agregar_curso(self, codigo_curso):
        cod = str(codigo_curso).strip()
        if cod not in self.cursos_inscriptos:
            self.cursos_inscriptos.append(cod)

    def remover_curso(self, codigo_curso):
        cod = str(codigo_curso).strip()
        if cod in self.cursos_inscriptos:
            self.cursos_inscriptos.remove(cod)


class Curso:
    def __init__(self, nombre_curso, codigo_curso, profesor, capacidad_maxima):
        self.nombre_curso = str(nombre_curso).strip()
        self.codigo_curso = str(codigo_curso).strip()
        self.profesor = str(profesor).strip()
        try:
            self.capacidad_maxima = int(capacidad_maxima)
        except:
            self.capacidad_maxima = 0
        self.inscriptos = [] 

    def get_nombre(self):
        return self.nombre_curso

    def set_nombre(self, nuevo_nombre):
        self.nombre_curso = str(nuevo_nombre).strip()

    def get_codigo(self):
        return self.codigo_curso

    def get_profesor(self):
        return self.profesor

    def set_profesor(self, nuevo_profesor):
        self.profesor = str(nuevo_profesor).strip()

    def get_capacidad(self):
        return self.capacidad_maxima

    def set_capacidad(self, nueva_capacidad):
        try:
            self.capacidad_maxima = int(nueva_capacidad)
        except:
            pass

    def get_inscriptos(self):
        return list(self.inscriptos)

    def contar_inscriptos(self):
        return len(self.inscriptos)

    def cupos_disponibles(self):
        return max(0, self.capacidad_maxima - self.contar_inscriptos())

    def hay_cupo(self):
        return self.contar_inscriptos() < self.capacidad_maxima

    def inscribir(self, matricula):
        m = str(matricula).strip()
        if m not in self.inscriptos and self.hay_cupo():
            self.inscriptos.append(m)
            return True
        return False

    def dar_baja(self, matricula):
        m = str(matricula).strip()
        if m in self.inscriptos:
            self.inscriptos.remove(m)
            return True
        return False


class Inscripcion:
    def __init__(self, matricula, codigo_curso):
        self.matricula = str(matricula).strip()
        self.codigo_curso = str(codigo_curso).strip()


class Facultad:
    def __init__(self):
        self.estudiantes = {}   
        self.cursos = {}  
        self.inscripciones = {} 

    # --- Estudiantes ---
    def registrar_estudiante(self, nombre, apellido, matricula, carrera):
        matricula = str(matricula).strip()
        if not matricula or matricula in self.estudiantes:
            return False
        self.estudiantes[matricula] = Estudiante(nombre, apellido, matricula, carrera)
        return True

    def buscar_estudiante(self, matricula):
        return self.estudiantes.get(str(matricula).strip())

    # --- Cursos ---
    def registrar_curso(self, nombre_curso, codigo_curso, profesor, capacidad_maxima):
        codigo_curso = str(codigo_curso).strip()
        if not codigo_curso or codigo_curso in self.cursos:
            return False
        self.cursos[codigo_curso] = Curso(nombre_curso, codigo_curso, profesor, capacidad_maxima)
        return True

    def buscar_curso(self, codigo_curso):
        return self.cursos.get(str(codigo_curso).strip())

    # --- Inscripciones ---
    def inscribir_estudiante(self, matricula, codigo_curso):
        matricula = str(matricula).strip()
        codigo_curso = str(codigo_curso).strip()

        est = self.buscar_estudiante(matricula)
        if not est:
            return "El estudiante no existe."
        cur = self.buscar_curso(codigo_curso)
        if not cur:
            return "El curso no existe."

        clave = f"{matricula}|{codigo_curso}"
        if clave in self.inscripciones:
            return "El estudiante ya está inscripto en ese curso."

        if not cur.hay_cupo():
            return "No hay cupos disponibles en el curso."

        if cur.inscribir(matricula):
            est.agregar_curso(codigo_curso)
            self.inscripciones[clave] = Inscripcion(matricula, codigo_curso)
            return "Inscripción realizada con éxito."
        return "No se pudo realizar la inscripción."

    def baja_estudiante(self, matricula, codigo_curso):
        matricula = str(matricula).strip()
        codigo_curso = str(codigo_curso).strip()

        cur = self.buscar_curso(codigo_curso)
        if not cur:
            return "El curso no existe."

        est = self.buscar_estudiante(matricula)
        if not est:
            return "El estudiante no existe."

        clave = f"{matricula}|{codigo_curso}"
        if clave not in self.inscripciones:
            return "El estudiante no está inscripto en ese curso."

        if cur.dar_baja(matricula):
            est.remover_curso(codigo_curso)
            del self.inscripciones[clave]
            return "Baja registrada con éxito."
        return "No se pudo registrar la baja."

    # --- Consultas ---
    def estado_cursos(self):
        filas = []
        for c in self.cursos.values():
            filas.append("({}) {} — Prof.: {} | Inscriptos: {}/{} | Cupos disp.: {}"
                         .format(c.get_codigo(), c.get_nombre(), c.get_profesor(),
                                 c.contar_inscriptos(), c.get_capacidad(), c.cupos_disponibles()))
        return filas

    def estado_estudiantes(self):
        filas = []
        for e in self.estudiantes.values():
            cursos = e.get_cursos()
            if cursos:
                lista = ", ".join(cursos)
                filas.append("{} — {}, {} (Carrera: {}): cursos -> {}".format(
                    e.get_matricula(), e.get_apellido(), e.get_nombre(), e.get_carrera(), lista))
            else:
                filas.append("{} — {}, {} (Carrera: {}): sin cursos inscriptos".format(
                    e.get_matricula(), e.get_apellido(), e.get_nombre(), e.get_carrera()))
        return filas


def _input_no_vacio(msj):
    s = input(msj).strip()
    while not s:
        print("Por favor, no dejar vacío.")
        s = input(msj).strip()
    return s

# ================== MENU ==================
def ejecutar_menu():
    fac = Facultad()
    opciones = {
        "1": "Registrar estudiante",
        "2": "Registrar curso",
        "3": "Inscribir estudiante en curso",
        "4": "Dar de baja estudiante de curso",
        "5": "Listar cursos",
        "6": "Listar estudiantes",
        "7": "Buscar estudiante por matrícula",
        "8": "Buscar curso por código",
        "9": "Salir"
    }

    while True:
        print("\n=== Sistema de Gestión de Facultad ===")
        for k, v in opciones.items():
            print("{}. {}".format(k, v))

        eleccion = input("Elegí una opción: ").strip()

        if eleccion == "1":
            nombre   = _input_no_vacio("Nombre: ")
            apellido = _input_no_vacio("Apellido: ")
            matric   = _input_no_vacio("Matrícula (ID único): ")
            carrera  = _input_no_vacio("Carrera: ")
            ok = fac.registrar_estudiante(nombre, apellido, matric, carrera)
            print("Estudiante registrado." if ok else "No se pudo registrar (matrícula duplicada o inválida).")

        elif eleccion == "2":
            nom_curso = _input_no_vacio("Nombre del curso: ")
            cod_curso = _input_no_vacio("Código del curso: ")
            profesor  = _input_no_vacio("Profesor/a encargado/a: ")
            capacidad = _input_no_vacio("Capacidad máxima: ")
            ok = fac.registrar_curso(nom_curso, cod_curso, profesor, capacidad)
            print("Curso registrado." if ok else "No se pudo registrar (código duplicado o inválido).")

        elif eleccion == "3":
            matric = _input_no_vacio("Matrícula del estudiante: ")
            cod    = _input_no_vacio("Código del curso: ")
            print(fac.inscribir_estudiante(matric, cod))

        elif eleccion == "4":
            matric = _input_no_vacio("Matrícula del estudiante: ")
            cod    = _input_no_vacio("Código del curso: ")
            print(fac.baja_estudiante(matric, cod))

        elif eleccion == "5":
            filas = fac.estado_cursos()
            if not filas:
                print("No hay cursos registrados.")
            else:
                print("\n-- Estado de cursos --")
                for f in filas:
                    print("·", f)

        elif eleccion == "6":
            filas = fac.estado_estudiantes()
            if not filas:
                print("No hay estudiantes registrados.")
            else:
                print("\n-- Estado de estudiantes --")
                for f in filas:
                    print("·", f)

        elif eleccion == "7":
            matric = _input_no_vacio("Matrícula a buscar: ")
            e = fac.buscar_estudiante(matric)
            if not e:
                print("No existe un estudiante con esa matrícula.")
            else:
                cursos = ", ".join(e.get_cursos()) if e.get_cursos() else "sin cursos inscriptos"
                print("{} — {}, {} (Carrera: {}) :: {}".format(
                    e.get_matricula(), e.get_apellido(), e.get_nombre(), e.get_carrera(), cursos))

        elif eleccion == "8":
            cod = _input_no_vacio("Código de curso a buscar: ")
            c = fac.buscar_curso(cod)
            if not c:
                print("No existe un curso con ese código.")
            else:
                print("({}) {} — Prof.: {} | Inscriptos: {}/{} | Cupos disp.: {}".format(
                    c.get_codigo(), c.get_nombre(), c.get_profesor(),
                    c.contar_inscriptos(), c.get_capacidad(), c.cupos_disponibles()))

        elif eleccion == "9":
            print("¡Chau!")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    # Para uso interactivo en consola
    ejecutar_menu()
