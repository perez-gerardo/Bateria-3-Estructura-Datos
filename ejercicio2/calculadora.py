
from arbol_expresion import ArbolExpresion, DivisionPorCeroError, SintaxisInvalidaError
from historial import Historial


class Calculadora:
    """
    Calculadora basica con arbol de expresion.
    
    Integra:
    - ArbolExpresion: Para evaluar expresiones
    - Historial: Para guardar ultimas 10 expresiones
    """
    
    def __init__(self):
        """Constructor: inicializa la calculadora."""
        self.arbol = ArbolExpresion()
        self.historial = Historial()
    
    def evaluar_expresion(self, expresion: str) -> float:
        """
        Evalua una expresion matematica.
        
        :param expresion: Expresion en notacion infija
        :return: Resultado numerico
        :raises SintaxisInvalidaError: Si la expresion es invalida
        :raises DivisionPorCeroError: Si hay division por cero
        """
        # Construir arbol desde expresion infija
        self.arbol.construir_desde_infija(expresion)
        
        # Evaluar recursivamente
        resultado = self.arbol.evaluar()
        
        # Guardar en historial
        self.historial.agregar(expresion, resultado)
        
        return resultado
    
    def mostrar_arbol(self):
        """Muestra la estructura del arbol actual."""
        self.arbol.mostrar_arbol_simple()
    
    def mostrar_recorridos(self):
        """Muestra los recorridos del arbol."""
        if self.arbol.esta_vacio():
            print("[!] No hay arbol para mostrar")
            return
        
        print("\n" + "=" * 60)
        print("RECORRIDOS DEL ARBOL")
        print("=" * 60)
        
        print("\n--- Inorder (expresion original) ---")
        inorder = self.arbol.recorrido_inorder()
        print(" ".join(inorder))
        
        print("\n--- Postorder (notacion postfija) ---")
        postorder = self.arbol.recorrido_postorder()
        print(" ".join(postorder))
        
        print("\n--- Preorder (notacion prefija) ---")
        preorder = self.arbol.recorrido_preorder()
        print(" ".join(preorder))
    
    def mostrar_historial(self):
        """Muestra el historial de expresiones."""
        self.historial.mostrar_historial()
    
    def limpiar_arbol(self):
        """Limpia el arbol actual."""
        self.arbol = ArbolExpresion()
        print("[OK] Arbol limpiado")

