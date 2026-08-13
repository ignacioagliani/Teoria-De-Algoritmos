from random import choice as eleccion_aleatoria

VERTICE_INVALIDO = "Vertice/s Invalido"

class Grafo:
    def __init__(self,es_dirigido=False,vertices=[]):
        """
        Crea una instancia de Grafo.
        Si se invoca a Grafo() sin parametros, crea un grafo no dirigido y sin vertices.
        Si se quiere un grafo dirigido, el primer parametro de 'Grafo' debe ser True.
        Si se necesita crear un grafo con vertices especificos, el segundo parametro debe ser una lista con ellos.
        """
        self.dirigido = es_dirigido
        self.grafo = {v:{} for v in vertices}

    def agregar_vertice(self,v):
        """
        agregar_vertice recibe un vertice a agregar al grafo y lo añade. Si el vertice ya existe, no hace nada.
        """
        if v not in self.grafo: self.grafo[v] = {}

    def borrar_vertice(self,v):
        """
        borrar_vertice recibe un vertice a borrar. Si existe en el grafo, lo borra. Si no existe, lanza una
        excepcion.
        """
        if v not in self.grafo: raise KeyError(VERTICE_INVALIDO)

        for w in self.adyacentes(v):
            if v in self.grafo[w]: del self.grafo[w][v]
        del self.grafo[v]

    def agregar_arista(self,v,w,peso):
        """
        agregar_arista añade una arista al grafo con su respectivo peso si ambos vertices existen. Lanza
        una excepcion si alguno de los dos vertices no esta en el grafo.
        """
        if v not in self.grafo or not w in self.grafo: raise KeyError(VERTICE_INVALIDO)

        self.grafo[v][w] = peso
        if not self.dirigido:
            self.grafo[w][v] = peso

    def borrar_arista(self,v,w):
        """
        borrar_arista borra una arista entre dos vertices 'v' y 'w' si existe. Si no estan unidos,
        lanza una excepcion.
        """
        if not self.estan_unidos(v,w): raise KeyError(VERTICE_INVALIDO)
        del self.grafo[v][w]
        if not self.dirigido:
            del self.grafo[w][v]

    def estan_unidos(self,v,w):
        """
        estan_unidos devuelve True si el vertice 'v' esta unido al vertice 'w' o False en caso contrario.
        """
        return w in self.grafo[v]

    def peso_arista(self,v,w):
        """
        peso_arista devuelve el peso de la arista que une a 'v' con 'w' si existe dicha arista. En otro caso, lanza
        una excepcion.
        """
        if not self.estan_unidos(v,w): raise KeyError(VERTICE_INVALIDO)
        return self.grafo[v][w]

    def obtener_vertices(self):
        """
        obtener_vertices devuelve una lista con todos los vertices del grafo.
        """
        return [v for v in self.grafo]

    def vertice_aleatorio(self):
        """
        vertice_aleatorio devuelve un vertice aleatorio en el grafo. Si el grafo no tiene vertices, devuelve None.
        """
        if len(self.grafo) != 0: return eleccion_aleatoria(list(self.grafo.keys()))
        return None
    
    def adyacentes(self,v):
        """
        adyacentes recive un vertice 'v' y devuelve una lista con sus adyacentes si exite 'v' en el grafo. En otro caso,
        lanza una excepcion.
        """
        if v not in self.grafo: raise KeyError(VERTICE_INVALIDO)
        return list(self.grafo[v].keys())

    def __len__(self):
        """
        Permite usar la funcion len() de Python para devolver el largo (cantidad de vertices) del grafo.
        """
        return len(self.grafo)

    def __iter__(self):
        """
        Permite iterar los vertices de un grafo haciendo 'for v in grafo'
        """
        return iter(self.grafo)
