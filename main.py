from lark import Lark
from graphviz import Digraph

# Definir la gramática
grammar = """
?start: expr

?expr: expr "+" term   -> suma
     | term

?term: term "*" factor -> mult
     | factor

?factor: NUMBER        -> numero
       | "(" expr ")"

%import common.NUMBER
%import common.WS
%ignore WS
"""

# Crear el parser
parser = Lark(grammar)

# Cadena a analizar
cadena = "3 + 4 * 5"

# Parsear la cadena
tree = parser.parse(cadena)


# Función para dibujar el AST
def dibujar_ast(tree):

    dot = Digraph()
    contador = 0

    def recorrer(nodo, padre=None):
        nonlocal contador
        actual = str(contador)
        contador += 1

        if hasattr(nodo, "data"):
            etiqueta = nodo.data
        else:
            etiqueta = str(nodo)

        dot.node(actual, etiqueta)

        if padre is not None:
            dot.edge(padre, actual)

        if hasattr(nodo, "children"):
            for hijo in nodo.children:
                recorrer(hijo, actual)

    recorrer(tree)
    return dot


# Generar el árbol
ast = dibujar_ast(tree)

# Guardar imagen
ast.render("arbol_sintaxis", format="png", view=True)
