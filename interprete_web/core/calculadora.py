# Intérprete Visitor (calculadora.py)

import sys
from antlr4 import *
from interprete_web.core.CalculadoraLexer import CalculadoraLexer
from interprete_web.core.CalculadoraParser import CalculadoraParser
from interprete_web.core.CalculadoraVisitor import CalculadoraVisitor

# Definición del Intérprete/Visitor personalizado
class Calculadora(CalculadoraVisitor):
    def __init__(self):
        # Almacena el estado de las variables (diccionario) [cite: 91]
        self.variables = {} 

    # 1. Implementa la lógica de Asignación [cite: 90]
    def visitAsignacion(self, ctx):
        # ID está en ctx.ID(), la expresión a evaluar está en ctx.expresion()
        var_name = ctx.ID().getText()
        # Evalúa la expresión llamando recursivamente al visitor para el subárbol
        value = self.visit(ctx.expresion()) 
        # Almacena el resultado en el diccionario de variables [cite: 91]
        self.variables[var_name] = value
        return value

    # 2. Implementa la lógica de Expresión (Suma y Resta) [cite: 92, 93]
    def visitExpresion(self, ctx):
        # El primer valor (término) es el valor base [cite: 63]
        result = self.visit(ctx.termino(0)) 
        
        # Itera sobre los operadores (+) y (-) y los términos subsiguientes
        for i in range(1, len(ctx.termino())):
            op = ctx.getChild(i * 2 - 1).getText() # El operador está entre términos
            right = self.visit(ctx.termino(i))
            
            if op == '+':
                result += right
            elif op == '-':
                result -= right
        return result

    # 3. Implementa la lógica de Término (Multiplicación y División) [cite: 92, 93]
    def visitTermino(self, ctx):
        # El primer valor (factor) es el valor base [cite: 66]
        result = self.visit(ctx.factor(0)) 
        
        # Itera sobre los operadores (*) y (/) y los factores subsiguientes
        for i in range(1, len(ctx.factor())):
            op = ctx.getChild(i * 2 - 1).getText() 
            right = self.visit(ctx.factor(i))
            
            if op == '*':
                result *= right
            elif op == '/':
                if right == 0:
                    raise ZeroDivisionError("Error: División por cero")
                result /= right
        return result

    # 4. Implementa la lógica de Factor (Números/Variables/Paréntesis) [cite: 96, 97]
    def visitFactor(self, ctx):
        if ctx.NUM():
            return int(ctx.NUM().getText()) # Caso base: Número literal [cite: 97]
        if ctx.ID():
            var_name = ctx.ID().getText()
            if var_name not in self.variables:
                raise NameError(f"Error: Variable '{var_name}' no definida")
            return self.variables[var_name] # Caso base: Valor de variable [cite: 97]
        if ctx.expresion():
            return self.visit(ctx.expresion()) # Caso: Expresión entre paréntesis

    # 5. Implementa la lógica de Condición
    def visitCondicion(self, ctx):
        left = self.visit(ctx.expresion(0))
        op = ctx.getChild(1).getText()
        right = self.visit(ctx.expresion(1))

        if op == '>':
            return left > right
        elif op == '<':
            return left < right
        elif op == '==':
            return left == right
        return False

    # 6. Implementa la lógica de Condicional (if) [cite: 98, 99]
    def visitCondicional(self, ctx):
        # Evalúa la condición booleana [cite: 99]
        if self.visit(ctx.condicion()):
            # Si es True, visita el bloque de código (programa) dentro del if [cite: 99]
            self.visit(ctx.programa())
        return None

# Función principal para la ejecución
def main(file_path):
    # Lee el código fuente
    input_stream = FileStream(file_path)
    
    # Crea el Lexer y el Parser [cite: 24, 26]
    lexer = CalculadoraLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = CalculadoraParser(stream)
    
    # Obtiene el árbol sintáctico (AST) [cite: 27]
    tree = parser.programa()
    
    # Inicializa y ejecuta el Visitor (Intérprete) [cite: 28, 29]
    visitor = Calculadora()
    visitor.visit(tree)
    
    print("\n--- Resultado de la Ejecución ---")
    print(f"Estado final de variables: {visitor.variables}")
    
# Ejecución del archivo
if __name__ == '__main__':
    if len(sys.argv) > 1:
        main(sys.argv[1])
    else:
        print("Uso: python calculadora.py <ruta_del_archivo_de_codigo>")