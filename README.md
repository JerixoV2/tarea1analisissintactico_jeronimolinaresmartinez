# Generador de Árbol de Sintaxis Abstracto (AST) en Python

Este proyecto implementa un programa en **Python** que recibe una
**gramática formal** y una **cadena de entrada**, analiza la cadena
utilizando dicha gramática y genera su **Árbol de Sintaxis Abstracto
(AST)** de forma visual.

El programa utiliza la librería **Lark** para realizar el análisis
sintáctico y **Graphviz** para generar la representación gráfica del
árbol.

------------------------------------------------------------------------

# Objetivo del proyecto

El objetivo de este proyecto es demostrar el proceso básico de análisis
sintáctico en lenguajes formales, generando la representación
estructural de una cadena mediante un **Árbol de Sintaxis Abstracto
(AST)**.

Esto es un concepto fundamental en áreas como:

-   compiladores
-   intérpretes
-   análisis de lenguajes formales
-   procesamiento de lenguajes

El AST permite representar la estructura lógica de una expresión
eliminando elementos innecesarios de la gramática.

------------------------------------------------------------------------

# Funcionamiento del programa

El programa funciona en varias etapas:

## 1. Definición de la gramática

Primero se define una gramática utilizando el formato compatible con
**Lark**.

Ejemplo de gramática usada en el proyecto:

    start: expr

    ?expr: expr "+" term   -> suma
         | term

    ?term: term "*" factor -> mult
         | factor

    ?factor: NUMBER        -> numero
           | "(" expr ")"

    %import common.NUMBER
    %import common.WS
    %ignore WS

Esta gramática permite analizar **expresiones aritméticas** con:

-   suma
-   multiplicación
-   paréntesis
-   números

------------------------------------------------------------------------

## 2. Análisis sintáctico (Parsing)

El programa utiliza **Lark** para:

1.  Leer la gramática
2.  Analizar la cadena de entrada
3.  Construir el árbol de derivación

Ejemplo de cadena analizada:

    3 + 4 * 5

Durante el parsing se genera una estructura de árbol que representa cómo
la cadena se deriva de la gramática.

------------------------------------------------------------------------

## 3. Construcción del AST

Una vez generado el árbol por el parser, el programa recorre cada nodo y
construye una representación compatible con **Graphviz**.

Se realiza un recorrido recursivo del árbol donde:

-   cada nodo se convierte en un nodo del grafo
-   cada relación padre-hijo se convierte en una arista

Esto permite representar visualmente la estructura sintáctica.

------------------------------------------------------------------------

## 4. Generación del árbol visual

Finalmente, **Graphviz** genera una imagen del árbol sintáctico.

El resultado se guarda como:

    arbol_sintaxis.png

Ejemplo conceptual del árbol generado:

            suma
           /    \
       numero   mult
         |      /   \
         3   numero numero
              |      |
              4      5

------------------------------------------------------------------------

# Estructura del proyecto

Ejemplo de organización del repositorio:

    AST-Generator
    │
    ├── main.py
    ├── README.md
    └── arbol_sintaxis.png

------------------------------------------------------------------------

# Dependencias

Este proyecto requiere:

-   Python 3
-   Lark
-   Graphviz

------------------------------------------------------------------------

# Instalación de dependencias

Debido a restricciones en algunas distribuciones Linux como Kali Linux,
se recomienda usar un entorno virtual.

## 1. Instalar soporte para entornos virtuales

    sudo apt install python3-venv

## 2. Crear el entorno virtual

Dentro de la carpeta del proyecto:

    python3 -m venv venv

## 3. Activar el entorno virtual

    source venv/bin/activate

## 4. Instalar las librerías de Python

    pip install lark graphviz

## 5. Instalar Graphviz en el sistema

    sudo apt install graphviz

------------------------------------------------------------------------

# Cómo ejecutar el programa

1.  Entrar a la carpeta del proyecto

```{=html}
<!-- -->
```
    cd proyecto

2.  Activar el entorno virtual

```{=html}
<!-- -->
```
    source venv/bin/activate

3.  Ejecutar el programa

```{=html}
<!-- -->
```
    python main.py

------------------------------------------------------------------------

# Resultado

Después de ejecutar el programa se generará un archivo:

    arbol_sintaxis.png

Este archivo contiene el **Árbol de Sintaxis Abstracto** generado a
partir de la cadena analizada.
