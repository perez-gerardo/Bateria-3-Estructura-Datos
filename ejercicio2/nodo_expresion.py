class NodoExpresion:
    """
    Clase que representa un nodo en un arbol binario de expresion.
    
    Atributos:
        valor (str): Operador (+, -, *, /, ^) o numero
        left (NodoExpresion): Hijo izquierdo
        right (NodoExpresion): Hijo derecho
    """
    
    def __init__(self, valor: str):
        """
        Constructor del nodo.
        
        :param valor: Operador o numero (como string)
        """
        self.valor = valor
        self.left = None
        self.right = None
    
    def es_operador(self) -> bool:
        """
        Verifica si el nodo es un operador.
        
        :return: True si es operador (+, -, *, /, ^)
        """
        return self.valor in ['+', '-', '*', '/', '^']
    
    def es_numero(self) -> bool:
        """
        Verifica si el nodo es un numero.
        
        :return: True si es numero
        """
        return not self.es_operador()
    
    def getValor(self) -> str:
        """Obtiene el valor del nodo."""
        return self.valor
    
    def getLeft(self):
        """Obtiene el hijo izquierdo."""
        return self.left
    
    def getRight(self):
        """Obtiene el hijo derecho."""
        return self.right
    
    def setValor(self, valor: str):
        """Establece el valor del nodo."""
        self.valor = valor
    
    def setLeft(self, left):
        """Establece el hijo izquierdo."""
        self.left = left
    
    def setRight(self, right):
        """Establece el hijo derecho."""
        self.right = right
    
    def __str__(self) -> str:
        """Representacion del nodo."""
        return f"Nodo({self.valor})"
    
    def __repr__(self) -> str:
        """Representacion tecnica del nodo."""
        left_val = self.left.getValor() if self.left else "None"
        right_val = self.right.getValor() if self.right else "None"
        return f"NodoExpresion(valor={self.valor!r}, left={left_val!r}, right={right_val!r})"

