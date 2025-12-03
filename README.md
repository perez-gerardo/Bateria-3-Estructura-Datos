# Batería 3: Sistema de Gestión de Datos

## 📋 Descripción

Proyecto académico del curso de **Estructura de Datos** que implementa dos sistemas completos usando estructuras de datos fundamentales:

1. **Ejercicio 1**: Lista de Reproducción Musical (Lista Doblemente Enlazada)
2. **Ejercicio 2**: Calculadora con Árbol de Expresión (Árbol Binario)

## 🎯 Objetivos

- Implementar estructuras de datos desde cero
- Aplicar conceptos de listas enlazadas y árboles binarios
- Desarrollar interfaces de usuario interactivas
- Manejar errores y validaciones

## 📁 Estructura del Proyecto

```
Bateria5/
├── ejercicio1/          # Lista de Reproducción Musical
│   ├── cancion.py       # Clase Cancion
│   ├── nodo.py          # Nodo para lista doblemente enlazada
│   ├── playlist.py      # Lista doblemente enlazada completa
│   └── main.py          # Menú interactivo
│
└── ejercicio2/          # Calculadora con Árbol de Expresión
    ├── nodo_expresion.py    # Nodo del árbol
    ├── arbol_expresion.py   # Árbol binario de expresión
    ├── historial.py         # Historial de expresiones
    ├── calculadora.py       # Clase principal
    └── main.py              # Menú interactivo
```

## 🎵 Ejercicio 1: Lista de Reproducción Musical

### Descripción
Reproductor musical que gestiona una playlist usando una **lista doblemente enlazada**. Permite navegar entre canciones, agregar/eliminar, y realizar búsquedas.

### Estructura de Datos
- **Lista Doblemente Enlazada**: Cada nodo tiene enlaces `anterior` y `siguiente`
- Punteros: `HEAD` (cabeza), `LAST` (cola), `ACTUAL` (canción reproduciendo)

### Funcionalidades
- ✅ Agregar canción al final
- ✅ Eliminar canción por posición (reconecta enlaces automáticamente)
- ✅ Buscar por título o artista
- ✅ Navegación: siguiente, anterior, primera, última
- ✅ Seleccionar canción por posición
- ✅ Mostrar todas las canciones
- ✅ Calcular duración total
- ✅ Encontrar canción más larga/corta
- ✅ Mostrar canciones por género

### Ejecutar
```bash
cd ejercicio1
python main.py
```

## 🧮 Ejercicio 2: Calculadora con Árbol de Expresión

### Descripción
Calculadora que evalúa expresiones matemáticas usando un **árbol binario de expresión**. Muestra la estructura interna de la expresión y guarda historial de cálculos.

### Estructura de Datos
- **Árbol Binario**: Nodos internos = operadores, Nodos hoja = números
- **Pila**: Para conversión infija→postfija y para historial
- **Recursión**: Para evaluación y recorridos

### Funcionalidades
- ✅ Evalúa expresiones: `+`, `-`, `*`, `/`, `^`
- ✅ Respeta precedencia de operadores
- ✅ Soporta paréntesis
- ✅ Muestra el árbol visualmente
- ✅ Recorridos: inorder, postorder, preorder
- ✅ Historial de últimas 10 expresiones
- ✅ Manejo de errores (división por cero, sintaxis)

### Ejemplo
```
Expresión: 3 + 4 * 2

Árbol:
   +
  / \
3     *
     / \
    4   2

Resultado: 11.0
```

### Ejecutar
```bash
cd ejercicio2
python main.py
```

## 🛠️ Tecnologías

- **Lenguaje**: Python 3.x
- **Estructuras de Datos**: Lista Doblemente Enlazada, Árbol Binario, Pila
- **Paradigma**: Programación Orientada a Objetos

## 📚 Conceptos Implementados

### Ejercicio 1
- Lista doblemente enlazada
- Enlaces bidireccionales (adelante/atrás)
- Reconexión de enlaces al eliminar nodos
- Navegación circular

### Ejercicio 2
- Árbol binario de expresión
- Conversión infija → postfija
- Construcción de árbol desde postfija
- Evaluación recursiva
- Recorridos de árbol (inorder, postorder, preorder)
- Visualización de estructuras

## 🚀 Instalación

1. Clonar el repositorio:
```bash
git clone <url-del-repositorio>
cd Bateria5
```

2. Ejecutar los ejercicios:
```bash
# Ejercicio 1
cd ejercicio1
python main.py

# Ejercicio 2
cd ejercicio2
python main.py
```

## 📝 Requisitos

- Python 3.6 o superior
- No se requieren librerías externas (solo biblioteca estándar)

## 👤 Autor

Proyecto desarrollado para el curso de Estructura de Datos - Batería 3

## 📄 Licencia

Este proyecto es de uso académico.

