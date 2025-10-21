import sys

def p(texto=""):
    print(texto, flush=True)

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class Lista_enlazada:
    def __init__(self):
        self.cabeza = None

    def insertar_final(self, dato):
        nuevo = Nodo(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
            p("Perfecto, cancion agregada.")
            return
        actual = self.cabeza
        while actual.siguiente:
            actual = actual.siguiente
        actual.siguiente = nuevo
        p("Perfecto, cancion agregada.")

    def eliminar_inicio(self):
        if self.cabeza is None:
            return None
        dato = self.cabeza.dato
        self.cabeza = self.cabeza.siguiente
        return dato

    def esta_vacia(self):
        return self.cabeza is None

    def mostrar(self):
        if self.cabeza is None:
            p("None")
            return
        actual = self.cabeza
        linea = []
        while actual:
            linea.append(str(actual.dato))
            actual = actual.siguiente
        p("-->".join(linea) + "-->None")

def pausa():
    try:
        input("Presiona Enter para continuar... ")
    except EOFError:
        pass

def menu():
    p("\n====== REPRODUCTOR DE MUSICA ======")
    p("1. Agregar cancion a la cola")
    p("2. Reproducir (eliminar) la primera cancion")
    p("3. Mostrar canciones en espera")
    p("4. Ver siguiente cancion")
    p("5. Salir")

def main():
    cola = Lista_enlazada()
    while True:
        menu()
        try:
            opcion = input("Selecciona una opcion: ").strip()
        except EOFError:
            p("\nNo hay entrada interactiva. Saliendo.")
            break

        if opcion == "1":
            cancion = input("Ingrese el nombre de la cancion: ").strip()
            if cancion:
                cola.insertar_final(cancion)
            else:
                p("Nombre vacio.")
            pausa()

        elif opcion == "2":
            c = cola.eliminar_inicio()
            if c is None:
                p("No hay canciones para reproducir.")
            else:
                p(f"Reproduciendo: {c}")
            pausa()

        elif opcion == "3":
            if cola.esta_vacia():
                p("No hay canciones en espera.")
            else:
                p("Lista de reproduccion actual:")
                cola.mostrar()
            pausa()

        elif opcion == "4":
            if cola.esta_vacia():
                p("No hay canciones en la cola.")
            else:
                p(f"Siguiente cancion: {cola.cabeza.dato}")
            pausa()

        elif opcion == "5":
            p("Cerrando el reproductor... Hasta luego.")
            break

        else:
            p("Opcion no valida. Intenta nuevamente.")
            pausa()

if __name__ == "__main__":
    
    try:
        sys.stdout.reconfigure(line_buffering=True)
    except Exception:
        pass
    main()
