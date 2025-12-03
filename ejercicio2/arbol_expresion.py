from nodo_expresion import NodoExpresion


class DivisionPorCeroError(Exception):
    """Error: Division por cero"""
    pass


class SintaxisInvalidaError(Exception):
    """Error: Sintaxis de expresion invalida"""
    pass


class ArbolExpresion:
    """
    Arbol binario de expresion para evaluar expresiones matematicas.
    Construye el arbol desde notacion infija, lo evalúa recursivamente
    y permite visualizarlo.
    """
    
    # Precedencia de operadores: ^ > * / > + -
    PRECEDENCIA = {
        '(': 0,
        ')': 0,
        '+': 1,
        '-': 1,
        '*': 2,
        '/': 2,
        '^': 3  # Potencia tiene mayor precedencia
    }
    
    def __init__(self):
        """Constructor: inicializa el arbol vacio."""
        self.root = None  # HEAD del arbol (raiz)
    
   
    def infija_a_postfija(self, expresion: str) -> str:
        """
        Convierte una expresion infija a notacion postfija.
        Usa una pila para respetar la precedencia de operadores.
        
        :param expresion: Expresion en notacion infija (ej: "3 + 4 * 2")
        :return: Expresion en notacion postfija (ej: "3 4 2 * +")
        :raises SintaxisInvalidaError: Si la expresion es invalida
        """
        # Limpiar espacios
        expresion = expresion.replace(" ", "")
        
        if not expresion:
            raise SintaxisInvalidaError("La expresion esta vacia")
        
        stack = []  # Pila para operadores
        postfija = []  # Resultado final
        
        i = 0
        while i < len(expresion):
            char = expresion[i]
            
            # Numeros: leer completo (puede ser 123 o 12.34)
            if char.isdigit() or char == '.':
                numero = ""
                while i < len(expresion) and (expresion[i].isdigit() or expresion[i] == '.'):
                    numero += expresion[i]
                    i += 1
                postfija.append(numero)
                i -= 1
            
            # Parentesis izquierdo: guardar en pila
            elif char == '(':
                stack.append(char)
            
            # Parentesis derecho: sacar operadores hasta encontrar '('
            elif char == ')':
                while stack and stack[-1] != '(':
                    postfija.append(stack.pop())
                if not stack:
                    raise SintaxisInvalidaError("Parentesis desbalanceados")
                stack.pop()  # Eliminar el '('
            
            # Operador: respetar precedencia
            elif char in self.PRECEDENCIA:
                # Sacar operadores con mayor o igual precedencia
                while (stack and 
                       stack[-1] != '(' and 
                       self.PRECEDENCIA.get(stack[-1], 0) >= self.PRECEDENCIA[char]):
                    postfija.append(stack.pop())
                stack.append(char)
            
            else:
                raise SintaxisInvalidaError(f"Caracter invalido: {char}")
            
            i += 1
        
        # Sacar operadores restantes de la pila
        while stack:
            if stack[-1] == '(':
                raise SintaxisInvalidaError("Parentesis desbalanceados")
            postfija.append(stack.pop())
        
        return " ".join(postfija)
    
  
    
    def construir_desde_postfija(self, postfija: str):
        """
        Construye el arbol de expresion desde notacion postfija.
        Usa una pila: numeros se agregan, operadores crean nodos con 2 hijos.
        
        :param postfija: Expresion en notacion postfija (ej: "3 4 2 * +")
        :raises SintaxisInvalidaError: Si la expresion es invalida
        """
        tokens = postfija.split()
        stack = []
        
        for token in tokens:
            if token in self.PRECEDENCIA:
                # Operador: crear nodo con 2 hijos (operandos de la pila)
                if len(stack) < 2:
                    raise SintaxisInvalidaError("Expresion invalida: faltan operandos")
                
                nodo = NodoExpresion(token)
                right = stack.pop()  # Hijo derecho
                left = stack.pop()   # Hijo izquierdo
                nodo.setRight(right)
                nodo.setLeft(left)
                stack.append(nodo)  # Nodo operador vuelve a la pila
            else:
                # Numero: crear nodo hoja (sin hijos)
                try:
                    float(token)
                    nodo = NodoExpresion(token)
                    stack.append(nodo)
                except ValueError:
                    raise SintaxisInvalidaError(f"Token invalido: {token}")
        
        # Al final debe quedar solo la raiz del arbol
        if len(stack) != 1:
            raise SintaxisInvalidaError("Expresion invalida: demasiados operandos")
        
        self.root = stack.pop()  # HEAD del arbol
    
    def construir_desde_infija(self, expresion: str):
        """
        Construye el arbol desde una expresion infija.
        
        :param expresion: Expresion en notacion infija
        """
        postfija = self.infija_a_postfija(expresion)
        self.construir_desde_postfija(postfija)
    
   
    
    def evaluar(self, nodo=None) -> float:
        """
        Evalua el arbol de expresion recursivamente.
        Si es numero (hoja), retorna su valor.
        Si es operador, evalúa hijos y aplica la operación.
        
        :param nodo: Nodo desde donde evaluar (None = raiz)
        :return: Resultado numerico de la expresion
        :raises DivisionPorCeroError: Si hay division por cero
        """
        if nodo is None:
            if self.root is None:
                raise SintaxisInvalidaError("El arbol esta vacio")
            nodo = self.root
        
        # Caso base: si es numero (hoja), retornar su valor
        if nodo.es_numero():
            return float(nodo.getValor())
        
        # Caso recursivo: evaluar hijos primero, luego aplicar operacion
        operador = nodo.getValor()
        izquierdo = self.evaluar(nodo.getLeft())   # Evaluar subarbol izquierdo
        derecho = self.evaluar(nodo.getRight())    # Evaluar subarbol derecho
        
        # Aplicar la operacion correspondiente
        if operador == '+':
            return izquierdo + derecho
        elif operador == '-':
            return izquierdo - derecho
        elif operador == '*':
            return izquierdo * derecho
        elif operador == '/':
            if derecho == 0:
                raise DivisionPorCeroError("Division por cero")
            return izquierdo / derecho
        elif operador == '^':
            return izquierdo ** derecho
        else:
            raise SintaxisInvalidaError(f"Operador desconocido: {operador}")
    
   
    def recorrido_inorder(self, nodo=None, resultado=None) -> list:
        """
        Recorrido inorder (izquierda -> raiz -> derecha).
        Muestra la expresion original.
        
        :param nodo: Nodo desde donde recorrer
        :param resultado: Lista para acumular resultados
        :return: Lista con los valores en orden inorder
        """
        if resultado is None:
            resultado = []
        
        if nodo is None:
            if self.root is None:
                return resultado
            nodo = self.root
        
        # Agregar parentesis para operadores (muestra precedencia)
        if nodo.es_operador():
            resultado.append('(')
        
        # Recorrer: izquierda -> raiz -> derecha
        if nodo.getLeft():
            self.recorrido_inorder(nodo.getLeft(), resultado)
        resultado.append(nodo.getValor())
        if nodo.getRight():
            self.recorrido_inorder(nodo.getRight(), resultado)
        
        if nodo.es_operador():
            resultado.append(')')
        
        return resultado
    
    def recorrido_postorder(self, nodo=None, resultado=None) -> list:
        """
        Recorrido postorder (izquierda -> derecha -> raiz).
        Muestra la notacion postfija.
        
        :param nodo: Nodo desde donde recorrer
        :param resultado: Lista para acumular resultados
        :return: Lista con los valores en orden postorder
        """
        if resultado is None:
            resultado = []
        
        if nodo is None:
            if self.root is None:
                return resultado
            nodo = self.root
        
        # Recorrer: izquierda -> derecha -> raiz (notacion postfija)
        if nodo.getLeft():
            self.recorrido_postorder(nodo.getLeft(), resultado)
        if nodo.getRight():
            self.recorrido_postorder(nodo.getRight(), resultado)
        resultado.append(nodo.getValor())
        
        return resultado
    
    def recorrido_preorder(self, nodo=None, resultado=None) -> list:
        """
        Recorrido preorder (raiz -> izquierda -> derecha).
        
        :param nodo: Nodo desde donde recorrer
        :param resultado: Lista para acumular resultados
        :return: Lista con los valores en orden preorder
        """
        if resultado is None:
            resultado = []
        
        if nodo is None:
            if self.root is None:
                return resultado
            nodo = self.root
        
        # Recorrer: raiz -> izquierda -> derecha (notacion prefija)
        resultado.append(nodo.getValor())
        if nodo.getLeft():
            self.recorrido_preorder(nodo.getLeft(), resultado)
        if nodo.getRight():
            self.recorrido_preorder(nodo.getRight(), resultado)
        
        return resultado
    
    # ==========================================================================
    # VISUALIZACION DEL ARBOL
    # ==========================================================================
    
    def visualizar_arbol(self, nodo=None, prefijo="", es_ultimo=True):
        """
        Visualiza el arbol de forma jerarquica.
        
        :param nodo: Nodo a visualizar
        :param prefijo: Prefijo para la indentacion
        :param es_ultimo: Si es el ultimo hijo
        """
        if nodo is None:
            if self.root is None:
                print("[!] El arbol esta vacio")
                return
            nodo = self.root
        
        # Imprimir el nodo actual
        print(prefijo + ("└── " if es_ultimo else "├── ") + str(nodo.getValor()))
        
        # Actualizar prefijo para los hijos
        nuevo_prefijo = prefijo + ("    " if es_ultimo else "│   ")
        
        # Imprimir hijos
        hijos = []
        if nodo.getLeft():
            hijos.append(nodo.getLeft())
        if nodo.getRight():
            hijos.append(nodo.getRight())
        
        for i, hijo in enumerate(hijos):
            es_ultimo_hijo = (i == len(hijos) - 1)
            self.visualizar_arbol(hijo, nuevo_prefijo, es_ultimo_hijo)
    
    def _obtener_lineas_arbol(self, nodo=None, nivel=0, posicion=0, ancho_total=0):
        """
        Obtiene las lineas del arbol en formato centrado.
        Retorna lista de lineas y posiciones.
        """
        if nodo is None:
            nodo = self.root
            if nodo is None:
                return []
        
        # Calcular ancho necesario
        valor_str = str(nodo.getValor())
        ancho_nodo = len(valor_str)
        
        # Si es hoja, solo retornar el valor
        if nodo.getLeft() is None and nodo.getRight() is None:
            return [(nivel, posicion, valor_str)]
        
        # Obtener lineas de los hijos
        lineas = []
        if nodo.getLeft():
            lineas_izq = self._obtener_lineas_arbol(nodo.getLeft(), nivel + 2, posicion - 4, ancho_total)
            lineas.extend(lineas_izq)
        
        if nodo.getRight():
            lineas_der = self._obtener_lineas_arbol(nodo.getRight(), nivel + 2, posicion + 4, ancho_total)
            lineas.extend(lineas_der)
        
        # Agregar el nodo actual
        lineas.append((nivel, posicion, valor_str))
        
        # Agregar lineas de conexion
        if nodo.getLeft() or nodo.getRight():
            lineas.append((nivel + 1, posicion - 2, "/"))
            lineas.append((nivel + 1, posicion + 2, "\\"))
        
        return lineas
    
    def mostrar_arbol_formato_simple(self):
        """
        Muestra el arbol en formato simple y centrado como en el ejemplo.
        Ejemplo:
            +
           / \
          3   *
             / \
            4   2
        """
        if self.root is None:
            print("[!] El arbol esta vacio")
            return
        
        # Obtener todas las lineas
        lineas = self._obtener_lineas_arbol()
        
        if not lineas:
            return
        
        # Encontrar el rango de posiciones
        min_pos = min(pos for _, pos, _ in lineas)
        max_pos = max(pos for _, pos, _ in lineas)
        max_nivel = max(nivel for nivel, _, _ in lineas)
        
        # Normalizar posiciones
        lineas_normalizadas = []
        for nivel, pos, texto in lineas:
            lineas_normalizadas.append((nivel, pos - min_pos, texto))
        
        # Crear matriz de caracteres
        matriz = {}
        for nivel, pos, texto in lineas_normalizadas:
            for i, char in enumerate(texto):
                matriz[(nivel, pos + i)] = char
        
        # Imprimir
        print("\nArbol:")
        for nivel in range(max_nivel + 1):
            linea = ""
            for pos in range(max_pos - min_pos + 10):
                char = matriz.get((nivel, pos), " ")
                linea += char
            if linea.strip():  # Solo imprimir lineas no vacias
                print(linea)
    
    def _obtener_posiciones_nodos(self, nodo, nivel=0, posicion=0, posiciones=None):
        """
        Calcula las posiciones de todos los nodos para visualizacion.
        Retorna diccionario: {(nivel, posicion): valor}
        """
        if posiciones is None:
            posiciones = {}
        
        if nodo is None:
            return posiciones
        
        valor = str(nodo.getValor())
        posiciones[(nivel, posicion)] = valor
        
        # Espaciado proporcional segun el nivel
        if nivel == 0:
            offset = 3  # Raiz: hijos separados
        elif nivel == 2:
            offset = 2  # Segundo nivel
        else:
            offset = 1  # Niveles profundos
        
        # Calcular posiciones de hijos recursivamente
        if nodo.getLeft():
            posiciones = self._obtener_posiciones_nodos(nodo.getLeft(), nivel + 2, posicion - offset, posiciones)
        if nodo.getRight():
            posiciones = self._obtener_posiciones_nodos(nodo.getRight(), nivel + 2, posicion + offset, posiciones)
        
        return posiciones
    
    def _obtener_posiciones_conexiones(self, nodo, nivel=0, posicion=0, conexiones=None):
        """
        Calcula las posiciones de las lineas de conexion (/ \).
        Retorna lista de tuplas: [(nivel, posicion, caracter)]
        """
        if conexiones is None:
            conexiones = []
        
        if nodo is None:
            return conexiones
        
        tiene_izq = nodo.getLeft() is not None
        tiene_der = nodo.getRight() is not None
        
        if tiene_izq or tiene_der:
            # Mismo offset que para nodos
            if nivel == 0:
                offset = 3
            elif nivel == 2:
                offset = 2
            else:
                offset = 1
            
            # Agregar lineas de conexion
            if tiene_izq and tiene_der:
                conexiones.append((nivel + 1, posicion - 1, "/"))
                conexiones.append((nivel + 1, posicion + 1, "\\"))
            elif tiene_izq:
                conexiones.append((nivel + 1, posicion - 1, "/"))
            elif tiene_der:
                conexiones.append((nivel + 1, posicion + 1, "\\"))
            
            # Calcular conexiones de hijos recursivamente
            if tiene_izq:
                conexiones = self._obtener_posiciones_conexiones(nodo.getLeft(), nivel + 2, posicion - offset, conexiones)
            if tiene_der:
                conexiones = self._obtener_posiciones_conexiones(nodo.getRight(), nivel + 2, posicion + offset, conexiones)
        
        return conexiones
    
    def mostrar_arbol_simple(self):
        """Muestra el arbol de forma simple y centrada con alineacion correcta."""
        if self.root is None:
            print("[!] El arbol esta vacio")
            return
        
        print("\n" + "=" * 60)
        print("ESTRUCTURA DEL ARBOL DE EXPRESION")
        print("=" * 60)
        print()
        
        # Obtener todas las posiciones
        posiciones_nodos = self._obtener_posiciones_nodos(self.root, 0, 0)
        posiciones_conn = self._obtener_posiciones_conexiones(self.root, 0, 0)
        
        # Calcular rango de posiciones para centrar
        todas_posiciones = list(posiciones_nodos.keys()) + [(n, p) for n, p, _ in posiciones_conn]
        if not todas_posiciones:
            return
        
        min_pos = min(p for _, p in todas_posiciones)
        max_pos = max(p for _, p in todas_posiciones)
        max_nivel = max(n for n, _ in todas_posiciones)
        
        # Normalizar: hacer que la posicion minima sea 0
        posiciones_norm = {}
        for (n, p), v in posiciones_nodos.items():
            posiciones_norm[(n, p - min_pos)] = v
        
        conexiones_norm = []
        for n, p, c in posiciones_conn:
            conexiones_norm.append((n, p - min_pos, c))
        
        # Construir matriz de caracteres
        matriz = {}
        for (n, p), v in posiciones_norm.items():
            for i, char in enumerate(v):
                matriz[(n, p + i)] = char
        
        for n, p, c in conexiones_norm:
            matriz[(n, p)] = c
        
        # Imprimir nivel por nivel (alineado)
        for nivel in range(max_nivel + 1):
            linea = ""
            for pos in range(max_pos - min_pos + 10):
                char = matriz.get((nivel, pos), " ")
                linea += char
            if linea.strip():
                print(linea)
    
    def get_root(self):
        """Obtiene la raiz del arbol (HEAD)."""
        return self.root
    
    def esta_vacio(self) -> bool:
        """Verifica si el arbol esta vacio."""
        return self.root is None

