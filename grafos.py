import requests

class NodoPokemon:
    """Clase constructora para representar un nodo del grafo"""
    def __init__(self, nombre):
        self.nombre = nombre
        self.evoluciones = []  # Lista de nodos a los que evoluciona
    
    def agregar_evolucion(self, evolucion):
        self.evoluciones.append(evolucion)
    
    def __str__(self):
        return f"{self.nombre} -> {[e.nombre for e in self.evoluciones]}"

class GrafoEvolucion:
    """Clase constructora para el grafo de evolución"""
    def __init__(self):
        self.nodos = {}  # Diccionario: nombre -> objeto NodoPokemon
    
    def construir_desde_api(self, id_cadena=1):
        """Construye el grafo consumiendo la PokéAPI"""
        url = f"https://pokeapi.co/api/v2/evolution-chain/{id_cadena}/"
        
        try:
            respuesta = requests.get(url)
            datos = respuesta.json()
            self._procesar_cadena(datos['chain'])
            print("Grafo construido exitosamente desde la API")
        except Exception as e:
            print(f"Error al construir el grafo: {e}")
    
    def _procesar_cadena(self, cadena):
        """Método recursivo para procesar la cadena de evolución"""
        nombre_actual = cadena['species']['name']
        
        # Crear nodo si no existe
        if nombre_actual not in self.nodos:
            self.nodos[nombre_actual] = NodoPokemon(nombre_actual)
        
        nodo_actual = self.nodos[nombre_actual]
        
        # Procesar evoluciones
        for evolucion in cadena.get('evolves_to', []):
            nombre_evolucion = evolucion['species']['name']
            
            # Crear nodo de evolución si no existe
            if nombre_evolucion not in self.nodos:
                self.nodos[nombre_evolucion] = NodoPokemon(nombre_evolucion)
            
            nodo_evolucion = self.nodos[nombre_evolucion]
            nodo_actual.agregar_evolucion(nodo_evolucion)
            
            # Llamada recursiva
            self._procesar_cadena(evolucion)
    
    def obtener_lista_adyacencia(self):
        """Convierte el grafo a formato de lista de adyacencia"""
        lista_adyacencia = {}
        for nombre, nodo in self.nodos.items():
            lista_adyacencia[nombre] = [evolucion.nombre for evolucion in nodo.evoluciones]
        return lista_adyacencia
    
    def mostrar_grafo(self):
        """Muestra el grafo de forma legible"""
        print("Grafo de Evolución (con Clases Constructoras):")
        print("-" * 45)
        for nodo in self.nodos.values():
            print(nodo)
        print()

class BuscadorPokemon:
    """Clase constructora para la búsqueda binaria"""
    def __init__(self, lista_pokemon):
        self.lista_ordenada = sorted(lista_pokemon)
    
    def busqueda_binaria(self, objetivo):
        """Implementa búsqueda binaria clásica"""
        izquierda = 0
        derecha = len(self.lista_ordenada) - 1
        
        while izquierda <= derecha:
            medio = (izquierda + derecha) // 2
            elemento_medio = self.lista_ordenada[medio]
            
            if elemento_medio == objetivo:
                return True, medio
            elif elemento_medio < objetivo:
                izquierda = medio + 1
            else:
                derecha = medio - 1
        
        return False, -1
    
    def mostrar_lista(self):
        """Muestra la lista ordenada"""
        print(f"Lista ordenada para búsqueda: {self.lista_ordenada}")

def main():
    print("=== VERSIÓN CON CLASES CONSTRUCTORAS ===\n")
    
    # Fase 1: Construir grafo con clases
    print("FASE 1: Construcción del Grafo con Clases")
    grafo = GrafoEvolucion()
    grafo.construir_desde_api(1)
    grafo.mostrar_grafo()
    
    # Obtener lista de adyacencia para compatibilidad
    lista_adyacencia = grafo.obtener_lista_adyacencia()
    print("Lista de adyacencia:", lista_adyacencia)
    print()
    
    # Fase 2: Búsqueda binaria con clase
    print("FASE 2: Búsqueda Binaria con Clase")
    
    # Crear buscador con la lista de Pokémon
    nombres_pokemon = list(grafo.nodos.keys())
    buscador = BuscadorPokemon(nombres_pokemon)
    buscador.mostrar_lista()
    print()
    
    # Pruebas de búsqueda
    pruebas = [
        ("ivysaur", "Pokémon existente"),
        ("charmander", "Pokémon inexistente"), 
        ("venusaur", "Pokémon existente"),
        ("bulbasaur", "Pokémon existente")
    ]
    
    for objetivo, descripcion in pruebas:
        print(f"Buscando {descripcion}: '{objetivo}'")
        encontrado, posicion = buscador.busqueda_binaria(objetivo)
        
        if encontrado:
            print(f"✓ Encontrado en posición {posicion}")
        else:
            print(f"✗ No encontrado")
        print()

if __name__ == "__main__":
    main()