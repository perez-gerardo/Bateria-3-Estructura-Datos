from calculadora import Calculadora
from arbol_expresion import DivisionPorCeroError, SintaxisInvalidaError


def limpiar_pantalla():
    """Limpia la pantalla de la consola."""
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def pausar():
    """Pausa la ejecucion hasta que el usuario presione Enter."""
    input("\nPresione Enter para continuar...")


def mostrar_menu_principal():
    """Muestra el menu principal."""
    print("\n" + "=" * 60)
    print("       CALCULADORA CON ARBOL DE EXPRESION")
    print("       Estructura de Datos - Bateria 3")
    print("=" * 60)
    print("""
    +=========================================================+
    |                   MENU PRINCIPAL                        |
    +=========================================================+
    |  1. [=] Evaluar Expresion                               |
    |  2. [T] Ver Arbol de Expresion                           |
    |  3. [R] Ver Recorridos (Inorder, Postorder, Preorder)    |
    |  4. [H] Ver Historial (ultimas 10 expresiones)           |
    |  5. [X] Limpiar Arbol                                    |
    |  0. [S] Salir                                            |
    +=========================================================+
    """)


def leer_opcion(mensaje: str = "Seleccione una opcion: ") -> str:
    """Lee una opcion del usuario."""
    return input(mensaje).strip()


def leer_texto(mensaje: str, permitir_vacio: bool = False) -> str:
    """Lee un texto con validacion."""
    while True:
        texto = input(mensaje).strip()
        if not texto and not permitir_vacio:
            print("  [!] El campo no puede estar vacio.")
            continue
        return texto


def mostrar_operadores_soportados():
    """Muestra los operadores soportados."""
    print("""
    Operadores soportados:
      +  : Suma
      -  : Resta
      *  : Multiplicacion
      /  : Division
      ^  : Potenciacion
      ( ) : Parentesis para modificar precedencia
    
    Precedencia: ^ > * / > + -
    
    Ejemplos:
      3 + 4 * 2        = 11
      (2 + 3) * 4      = 20
      2 ^ 3            = 8
      10 / 2 + 3       = 8
    """)


def evaluar_expresion(calc: Calculadora):
    """Evalua una expresion matematica."""
    print("\n--- EVALUAR EXPRESION ---")
    mostrar_operadores_soportados()
    
    expresion = leer_texto("\nIngrese la expresion: ")
    
    try:
        resultado = calc.evaluar_expresion(expresion)
        
        print("\n" + "=" * 60)
        print("RESULTADO")
        print("=" * 60)
        print(f"\n  {expresion} = {resultado}")
        
        # Preguntar si quiere ver el arbol
        ver_arbol = leer_texto("\nDesea ver el arbol de expresion? (s/n): ")
        if ver_arbol.lower() == 's':
            calc.mostrar_arbol()
        
    except SintaxisInvalidaError as e:
        print(f"\n[ERROR DE SINTAXIS] {e}")
        print("  Verifique que la expresion este bien escrita.")
    except DivisionPorCeroError as e:
        print(f"\n[ERROR MATEMATICO] {e}")
    except Exception as e:
        print(f"\n[ERROR] {e}")


def ver_arbol(calc: Calculadora):
    """Muestra el arbol de expresion."""
    print("\n--- ARBOL DE EXPRESION ---")
    
    if calc.arbol.esta_vacio():
        print("[!] No hay arbol para mostrar. Evalua una expresion primero.")
        return
    
    calc.mostrar_arbol()
    
    print("\n[HEAD/ROOT] = Raiz del arbol")
    print("Los nodos internos son operadores")
    print("Los nodos hoja son numeros")


def ver_recorridos(calc: Calculadora):
    """Muestra los recorridos del arbol."""
    print("\n--- RECORRIDOS DEL ARBOL ---")
    
    if calc.arbol.esta_vacio():
        print("[!] No hay arbol para mostrar. Evalua una expresion primero.")
        return
    
    calc.mostrar_recorridos()


def ver_historial(calc: Calculadora):
    """Muestra el historial."""
    calc.mostrar_historial()


def limpiar_arbol(calc: Calculadora):
    """Limpia el arbol actual."""
    print("\n--- LIMPIAR ARBOL ---")
    
    confirmacion = leer_texto("Esta seguro de limpiar el arbol? (s/n): ")
    if confirmacion.lower() == 's':
        calc.limpiar_arbol()
    else:
        print("   Operacion cancelada.")


def main():
    """Funcion principal del programa."""
    calc = Calculadora()
    
    print("\n" + "=" * 60)
    print("       BIENVENIDO A LA CALCULADORA")
    print("=" * 60)
    
    # Bucle principal
    while True:
        mostrar_menu_principal()
        opcion = leer_opcion()
        
        if opcion == '1':
            evaluar_expresion(calc)
        elif opcion == '2':
            ver_arbol(calc)
        elif opcion == '3':
            ver_recorridos(calc)
        elif opcion == '4':
            ver_historial(calc)
        elif opcion == '5':
            limpiar_arbol(calc)
        elif opcion == '0':
            print("\nHasta pronto! Gracias por usar la Calculadora.")
            break
        else:
            print("[!] Opcion no valida. Intente nuevamente.")
        
        pausar()


# ==============================================================================
# PUNTO DE ENTRADA
# ==============================================================================

if __name__ == "__main__":
    main()

