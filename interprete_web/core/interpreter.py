# core/interpreter.py

from antlr4 import *
from .CalculadoraLexer import CalculadoraLexer
from .CalculadoraParser import CalculadoraParser
from .CalculadoraVisitor import CalculadoraVisitor

# ---------------------------------------------------------------------
# CLASE CALCULADORA (El Intérprete Visitor con Traza)
# ---------------------------------------------------------------------
class Calculadora(CalculadoraVisitor):
    def __init__(self):
        self.variables = {} 
        self.trace = [] # Lista para almacenar el rastro de ejecución

    def _log_step(self, line_number, description, current_state):
        """Registra un paso de ejecución en la traza."""
        self.trace.append({
            "line": line_number,
            "description": description,
            "state": current_state.copy()
        })

    def visitPrograma(self, ctx):
        return self.visitChildren(ctx)

    def visitAsignacion(self, ctx):
        line_number = ctx.start.line
        var_name = ctx.ID().getText()
        
        value = self.visit(ctx.expresion()) 
        
        self.variables[var_name] = value
        description = f"Asigna {value} a la variable '{var_name}'."
        self._log_step(line_number, description, self.variables)
        
        return value

    def visitCondicional(self, ctx):
        line_number = ctx.start.line
        condition_text = ctx.condicion().getText()
        
        result = self.visit(ctx.condicion())
        
        description = f"Evalúa la condición: ({condition_text}). Resultado: {result}."
        
        if result:
            description += " Entra al bloque de código."
            self.visit(ctx.programa())
        else:
            description += " Omite el bloque de código."

        self._log_step(line_number, description, self.variables)
        return None

    def visitCondicion(self, ctx):
        left = self.visit(ctx.expresion(0))
        op = ctx.getChild(1).getText()
        right = self.visit(ctx.expresion(1))

        if op == '>': return left > right
        elif op == '<': return left < right
        elif op == '==': return left == right
        return False

    def visitExpresion(self, ctx):
        result = self.visit(ctx.termino(0)) 
        
        for i in range(1, len(ctx.termino())):
            op = ctx.getChild(i * 2 - 1).getText()
            right = self.visit(ctx.termino(i))
            
            if op == '+': result += right
            elif op == '-': result -= right
        return result

    def visitTermino(self, ctx):
        result = self.visit(ctx.factor(0)) 
        
        for i in range(1, len(ctx.factor())):
            op = ctx.getChild(i * 2 - 1).getText() 
            right = self.visit(ctx.factor(i))
            
            if op == '*': result *= right
            elif op == '/': 
                if right == 0:
                    raise ZeroDivisionError(f"Error en la línea {ctx.start.line}: División por cero")
                result /= right
        return result

    def visitFactor(self, ctx):
        if ctx.NUM():
            return int(ctx.NUM().getText())
        if ctx.ID():
            var_name = ctx.ID().getText()
            if var_name not in self.variables:
                raise NameError(f"Error en la línea {ctx.start.line}: Variable '{var_name}' no definida")
            return self.variables[var_name]
        if ctx.expresion():
            return self.visit(ctx.expresion())


# ---------------------------------------------------------------------
# FUNCIÓN DE EJECUCIÓN (Llamada por Django)
# ---------------------------------------------------------------------
def ejecutar_codigo(codigo_fuente):
    try:
        input_stream = InputStream(codigo_fuente)
        lexer = CalculadoraLexer(input_stream)
        stream = CommonTokenStream(lexer)
        parser = CalculadoraParser(stream)
        
        tree = parser.programa()
        
        visitor = Calculadora()
        visitor.visit(tree)
        
        return {
            "success": True, 
            "final_variables": visitor.variables, 
            "trace": visitor.trace, 
            "error": None
        }

    except Exception as e:
        return {"success": False, "final_variables": None, "trace": [], "error": str(e)}