

grammar Calculadora;


programa: (sentencia)* ;

sentencia
    : asignacion
    | condicional
    ;

asignacion
    : ID '=' expresion ';'           // Asignación: ID = expresion; [cite: 60]
    ;

condicional
    : 'if' '(' condicion ')' '{' programa '}'  // if (condicion) { programa } [cite: 70]
    ;

// Regla para una condición booleana simple (ej: x > y)
condicion
    : expresion ('>' | '<' | '==') expresion
    ;

// Reglas de Expresión Aritmética (con precedencia)
// Multiplicación/División tienen más precedencia que Suma/Resta [cite: 72]
expresion
    : termino (('+' | '-') termino)* // Suma y resta de términos [cite: 65]
    ;

termino
    : factor (('*' | '/') factor)* // Multiplicación y división de factores [cite: 68]
    ;

factor
    : NUM                                // Número literal [cite: 47]
    | ID                                 // Uso de una variable [cite: 45]
    | '(' expresion ')'                  // Expresión entre paréntesis
    ;

// ------------------------------------------------
// REGLAS DEL LEXER (Léxicas/Tokens)
// ------------------------------------------------

// Tokens básicos [cite: 43]
ID: [a-zA-Z_][a-zA-Z_0-9]*;              // Identificadores de variables [cite: 45]
NUM: [0-9]+;                             // Números enteros [cite: 47, 48]

// Espacios y saltos de línea son ignorados por el parser [cite: 49, 50, 54]
WS: [\t\r\n]+ -> skip;