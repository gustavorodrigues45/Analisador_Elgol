import ply.lex as lex
import sys
import platform

# --- DEFINIÇÃO DOS TOKENS E REGRAS ---
tokens = (
    'IDENTIFICADOR',
    'ID_FUNCAO',
    'NUMERO',
    'PONTO',
    'ABRE_PARENTESES',
    'FECHA_PARENTESES',
    'VIRGULA',
    'OPERADOR_MAT',
    'RESERVADA',
)

reservadas = {
    'elgio': 'RESERVADA', 'numero': 'RESERVADA', 'NADA': 'RESERVADA',
    'NEG': 'RESERVADA', 'EXP': 'RESERVADA', 'enquanto': 'RESERVADA',
    'se': 'RESERVADA', 'entao': 'RESERVADA', 'senao': 'RESERVADA',
    'para': 'RESERVADA', 'inicio': 'RESERVADA', 'fim': 'RESERVADA',
    'maior': 'RESERVADA', 'menor': 'RESERVADA', 'igual': 'RESERVADA',
    'diferente': 'RESERVADA', 'migual': 'RESERVADA', 'Migual': 'RESERVADA',
}

t_PONTO = r'\.'
t_ABRE_PARENTESES = r'\('
t_FECHA_PARENTESES = r'\)'
t_VIRGULA = r','
t_OPERADOR_MAT = r'[\=%\+\-/x]'

def t_comentario(t):
    r'\*.*'
    pass

# Regra do identificador de função

def t_ID_FUNCAO(t):
    r'_[A-Z][a-zA-Z]{2,}[a-z]'
    return t

# Regra do identificador e palavras reservadas

def t_PALAVRA(t):
    r'[a-zA-Z]+'
    import re
    if t.value in reservadas:
        t.type = 'RESERVADA'
        return t
    if re.fullmatch(r'[A-Z][a-zA-Z]{2,}[a-z]', t.value):
        t.type = 'IDENTIFICADOR'
        return t
    print(f"Erro Léxico: '{t.value}' inválido (Linha {t.lineno})")

# Regra do número

def t_NUMERO(t):
    r'[1-9][0-9]*'
    t.value = int(t.value)
    return t

t_ignore = ' \t\r'

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)

def t_error(t):
    print(f"Erro Léxico: Caractere ilegal '{t.value[0]}' na linha {t.lineno}")
    t.lexer.skip(1)

lexer = lex.lex()

# --- INTERFACE DE CONSOLE ---

def executar_analise(texto):
    lexer.lineno = 1
    lexer.input(texto)

    print(f"\n{'Entrada':<10} | {'Valor':<15} | {'Tipo':<15}")
    print("-" * 46)

    contador_entrada = 1
    for tok in lexer:
        print(f"{contador_entrada:<10} | {str(tok.value):<15} | {tok.type:<15}")
        contador_entrada += 1

if __name__ == "__main__":
    tecla = "Ctrl+Z e Enter" if platform.system() == "Windows" else "Ctrl+D"

    print("Analisador Léxico Elgol")
    print(f"Digite seu código (pressione {tecla} numa linha vazia para finalizar):")

    try:
        entrada = sys.stdin.read()
        if entrada.strip():
            executar_analise(entrada)
        else:
            print("Nenhuma entrada fornecida.")
    except KeyboardInterrupt:
        print("\nOperação cancelada.")