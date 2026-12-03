# Actividad Semana 2 – Programación Orientada a Objetos

## Sistema básico de gestión de libros de una biblioteca

Este proyecto desarrolla un programa sencillo en Python que representa libros mediante una clase y objetos. Su finalidad es demostrar los conceptos básicos de programación orientada a objetos.

## Requisitos
- Python 3 instalado.
- Visual Studio Code (o cualquier IDE compatible con Python).

## Contenido del proyecto
- `main.py`: contiene la clase `Libro`, sus atributos y métodos, la creación de dos objetos y la demostración de su funcionamiento.

## Elementos de programación orientada a objetos

### Clase
`Libro`: representa un libro de una biblioteca.

### Atributos
- `titulo`: nombre del libro.
- `autor`: persona que escribió el libro.
- `paginas`: cantidad de páginas.
- `disponible`: indica si el libro está disponible para préstamo.

### Métodos
- `mostrar_informacion()`: presenta los datos del libro.
- `prestar()`: cambia el estado a prestado cuando está disponible.
- `devolver()`: cambia el estado a disponible cuando se devuelve.

### Objetos creados
- `libro1`: Cien años de soledad.
- `libro2`: El principito.

## Cómo ejecutar en Visual Studio Code
1. Descargue y descomprima el proyecto.
2. Abra la carpeta `actividad_poo_biblioteca` desde Visual Studio Code.
3. Abra el archivo `main.py`.
4. Si Python está instalado, seleccione el intérprete de Python correspondiente.
5. Ejecute el archivo con el botón **Run Python File** o desde la terminal integrada con:

   ```bash
   python main.py
   ```

   En algunos equipos puede ser necesario usar `py main.py` o `python3 main.py`.

## Publicación en GitHub
1. Inicie sesión en https://github.com/.
2. Cree un repositorio nuevo, por ejemplo: `actividad-semana-2-poo`.
3. Puede dejarlo público para facilitar la revisión del docente.
4. Suba `main.py` y este archivo `README.md` al repositorio.
5. Abra el repositorio y compruebe que ambos archivos aparecen.
6. Copie la dirección del repositorio y péguela en el espacio de entrega del EVA.

## Comprobación
Al ejecutar el programa se muestran los datos de los dos libros y se prueban las operaciones de préstamo y devolución. El programa también verifica que un libro prestado no pueda prestarse nuevamente hasta ser devuelto.
