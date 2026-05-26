KEYWORDS = {'IF', 'ELSE', 'WHILE', 'FOR'}
OPERATORS = {'=', '>', '<', '>=', '<=', '==', '!='}
SYMBOLS = {'(', ')', '{', '}'}

GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
BOLD = '\033[1m'
RESET = '\033[0m'


def color(text, code):
    return f"{code}{text}{RESET}"


def classify(token):
    if token in KEYWORDS:
        return 'keyword'
    elif token in OPERATORS:
        return 'operator'
    elif token in SYMBOLS:
        return 'symbol'
    elif token.lstrip('-').isdigit():
        return 'value'
    else:
        return 'identifier'


def show_classification(tokens):
    counts = {'keyword': 0, 'identifier': 0, 'operator': 0, 'value': 0, 'symbol': 0}
    print(color("Clasificaci\u00f3n de tokens:", CYAN))
    for t in tokens:
        tc = classify(t)
        counts[tc] += 1
        col = {'keyword': BOLD, 'identifier': CYAN, 'operator': YELLOW, 'value': GREEN, 'symbol': RED}.get(tc, '')
        print(f"  {t} -> {color(tc, col)}")
    labels = [('keyword', 'kw', BOLD), ('identifier', 'id', CYAN),
              ('operator', 'op', YELLOW), ('value', 'val', GREEN), ('symbol', 'sym', RED)]
    summary = ' | '.join(f"{color(lbl, col)}: {counts[k]}" for k, lbl, col in labels)
    print(f"  {summary}")
    print()


def reconstruct(tokens):
    pool = list(tokens)
    classified = {t: classify(t) for t in pool}

    if_tok = None
    for t in pool:
        if classified[t] == 'keyword':
            if_tok = t
            pool.remove(t)
            break

    has_open_paren = False
    if '(' in pool:
        pool.remove('(')
        has_open_paren = True

    id_tok = None
    for t in pool:
        if classified[t] == 'identifier':
            id_tok = t
            pool.remove(t)
            break

    op_tok = None
    for t in pool:
        if classified[t] == 'operator':
            op_tok = t
            pool.remove(t)
            break

    val_tok = None
    for t in pool:
        if classified[t] == 'value':
            val_tok = t
            pool.remove(t)
            break

    has_close_paren = False
    if ')' in pool:
        pool.remove(')')
        has_close_paren = True

    has_open_brace = False
    if '{' in pool:
        pool.remove('{')
        has_open_brace = True

    has_close_brace = False
    if '}' in pool:
        pool.remove('}')
        has_close_brace = True

    errors = []
    suggestions = []

    if if_tok is None:
        errors.append("Falta palabra clave IF")
        suggestions.append("Agregar IF al inicio de la sentencia")

    if not has_open_paren:
        errors.append("Falta par\u00e9ntesis de apertura (")
        suggestions.append("Agregar ( despu\u00e9s de IF")

    if id_tok is None:
        errors.append("Falta identificador en la condici\u00f3n")
        suggestions.append("Agregar variable (ej: x, y, contador)")
    elif op_tok and id_tok is None:
        errors.append(f"Falta identificador antes del operador {op_tok}")

    if op_tok is None:
        errors.append("Falta operador en la condici\u00f3n")
        suggestions.append("Agregar operador de comparaci\u00f3n (ej: >, <, =)")
    elif id_tok and val_tok is None:
        errors.append(f"Falta valor despu\u00e9s del operador {op_tok}")

    if val_tok is None:
        errors.append("Falta valor en la condici\u00f3n")
        suggestions.append("Agregar valor num\u00e9rico (ej: 0, 10, 100)")

    if not has_close_paren:
        errors.append("Falta par\u00e9ntesis de cierre )")
        suggestions.append("Agregar ) despu\u00e9s del valor")

    if not has_open_brace:
        errors.append("Falta llave de apertura {")
        suggestions.append("Agregar { despu\u00e9s de )")

    if not has_close_brace:
        errors.append("Falta llave de cierre }")
        suggestions.append("Agregar } al final del bloque")

    parts = []
    parts.append(if_tok if if_tok else "?")
    parts.append('(' if has_open_paren else '?')
    if id_tok:
        parts.append(id_tok)
    if op_tok:
        parts.append(op_tok)
    if val_tok:
        parts.append(val_tok)
    parts.append(')' if has_close_paren else '?')
    parts.append('{' if has_open_brace else '?')
    parts.append('}' if has_close_brace else '?')

    reconstructed = ' '.join(parts)

    if pool:
        extra = ' '.join(pool)
        reconstructed += f"  [+ extras: {extra}]"

    valid = len(errors) == 0
    return reconstructed, valid, errors, suggestions


def show_result(reconstructed, valid, errors, suggestions):
    if valid:
        print(color("Sentencia reconstruida:", BOLD))
        print(color(reconstructed, GREEN))
        print()
        print(color(" Estado: ", BOLD) + color("V\u00e1lida", GREEN))
    else:
        print(color("Sentencia reconstruida parcial:", BOLD))
        print(reconstructed)
        print()
        print(color(" Estado: ", BOLD) + color("Inv\u00e1lida", RED))
        print()
        print(color("Errores detectados:", RED))
        for err in errors:
            print(f"- {color(err, RED)}")
        print()
        print(color("Sugerencias:", YELLOW))
        for sug in suggestions:
            print(f"- {color(sug, YELLOW)}")


def main():
    print(color("=== Reconstructor Inteligente de Sentencias ===", BOLD))
    print("Comandos:  tokens separados por espacios  |  "
          + color("history", CYAN) + "  |  "
          + color("clear", CYAN) + "  |  "
          + color("salir", RED))
    print("(Ejemplo: x 10 = IF > ( ) {)")
    print()

    history = []
    while True:
        line = input("> ").strip()
        if not line:
            continue

        if line.lower() in ("salir", "exit", "q"):
            print(color("Programa terminado.", CYAN))
            break

        if line.lower() in ("clear", "cls"):
            print('\033[2J\033[H', end='')
            print(color("=== Reconstructor Inteligente de Sentencias ===", BOLD))
            print("Comandos:  tokens separados por espacios  |  "
                  + color("history", CYAN) + "  |  "
                  + color("clear", CYAN) + "  |  "
                  + color("salir", RED))
            print("(Ejemplo: x 10 = IF > ( ) {)")
            print()
            continue

        if line.lower() == "history":
            if not history:
                print(color("  (vac\u00edo)", YELLOW))
            else:
                print(color("Historial de entradas:", BOLD))
                for i, entry in enumerate(history, 1):
                    print(f"  {i}. {color(entry, CYAN)}")
            print()
            continue

        history.append(line)

        tokens = line.split()
        print()
        print(f"Tokens ingresados: {tokens}")
        print()

        show_classification(tokens)
        reconstructed, valid, errors, suggestions = reconstruct(tokens)
        show_result(reconstructed, valid, errors, suggestions)
        print("---")


if __name__ == "__main__":
    main()
