"""
Actividad Semana 2 - Programación Orientada a Objetos
Tema: Sistema básico de gestión de libros de una biblioteca.

Autor: Estudiante
Entorno recomendado: Visual Studio Code
Lenguaje: Python 3
"""

class Libro:
    """Representa un libro y permite gestionar su disponibilidad."""

    def __init__(self, titulo, autor, paginas):
        # Atributos del objeto
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
        self.disponible = True

    def mostrar_informacion(self):
        """Muestra los datos principales del libro."""
        estado = "Disponible" if self.disponible else "Prestado"
        print(f"Título: {self.titulo}")
        print(f"Autor: {self.autor}")
        print(f"Número de páginas: {self.paginas}")
        print(f"Estado: {estado}")

    def prestar(self):
        """Registra el préstamo del libro si está disponible."""
        if self.disponible:
            self.disponible = False
            print(f'El libro "{self.titulo}" fue prestado correctamente.')
        else:
            print(f'El libro "{self.titulo}" no está disponible para préstamo.')

    def devolver(self):
        """Registra la devolución del libro."""
        if not self.disponible:
            self.disponible = True
            print(f'El libro "{self.titulo}" fue devuelto correctamente.')
        else:
            print(f'El libro "{self.titulo}" ya se encuentra disponible.')


def main():
    """Crea objetos y demuestra el funcionamiento de la clase Libro."""

    # Creación de dos objetos diferentes a partir de la clase Libro
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 417)
    libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)

    print("=" * 55)
    print("        SISTEMA BÁSICO DE BIBLIOTECA")
    print("=" * 55)

    print("\n--- INFORMACIÓN DEL LIBRO 1 ---")
    libro1.mostrar_informacion()

    print("\n--- INFORMACIÓN DEL LIBRO 2 ---")
    libro2.mostrar_informacion()

    print("\n--- DEMOSTRACIÓN DE MÉTODOS ---")
    libro1.prestar()
    libro1.mostrar_informacion()

    print()
    libro1.devolver()
    libro1.mostrar_informacion()

    print()
    libro2.prestar()
    libro2.prestar()  # Comprueba que no se preste dos veces seguidas.

    print("\n--- ESTADO FINAL DE LOS LIBROS ---")
    print(f"{libro1.titulo}: {'Disponible' if libro1.disponible else 'Prestado'}")
    print(f"{libro2.titulo}: {'Disponible' if libro2.disponible else 'Prestado'}")

    print("\nPrograma ejecutado correctamente.")


if __name__ == "__main__":
    main()
