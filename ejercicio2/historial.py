class Historial:
    """
    Pila para guardar las ultimas 10 expresiones evaluadas.
    Si se llena, elimina la mas antigua (fondo de la pila).
    """
    
    CAPACIDAD_MAXIMA = 10
    
    def __init__(self):
        """Constructor: inicializa el historial vacio."""
        self.historial = []  # Lista que actua como pila
        self.size = 0
    
    def agregar(self, expresion: str, resultado: float):
        """
        Agrega una expresion y su resultado al historial.
        Si hay 10, elimina la mas antigua.
        
        :param expresion: Expresion evaluada
        :param resultado: Resultado numerico
        """
        entrada = {'expresion': expresion, 'resultado': resultado}
        
        # Si esta lleno, eliminar la mas antigua (FIFO)
        if self.size >= self.CAPACIDAD_MAXIMA:
            self.historial.pop(0)
            self.size -= 1
        
        # Agregar al final (mas reciente)
        self.historial.append(entrada)
        self.size += 1
    
    def obtener_historial(self) -> list:
        """
        Obtiene el historial completo (mas reciente primero).
        
        :return: Lista de entradas del historial
        """
        return list(reversed(self.historial))
    
    def mostrar_historial(self):
        """Muestra el historial completo."""
        if self.size == 0:
            print("\n[!] El historial esta vacio")
            return
        
        print("\n" + "=" * 60)
        print(f"HISTORIAL DE EXPRESIONES ({self.size}/{self.CAPACIDAD_MAXIMA})")
        print("=" * 60)
        
        historial_reverso = self.obtener_historial()
        for i, entrada in enumerate(historial_reverso, 1):
            print(f"\n{i}. {entrada['expresion']} = {entrada['resultado']}")
    
    def get_size(self) -> int:
        """Obtiene el tamano del historial."""
        return self.size
    
    def limpiar(self):
        """Limpia todo el historial."""
        self.historial = []
        self.size = 0

