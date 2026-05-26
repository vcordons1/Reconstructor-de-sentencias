# Reconstrucción Inteligente de Sentencias (Consola)

## Objetivo General

Desarrollar una aplicación en consola capaz de:

- Recibir tokens desordenados
- Intentar reconstruir automáticamente una sentencia válida
- Detectar errores sintácticos
- Sugerir correcciones cuando falten elementos

---

# Descripción del Sistema

El sistema funcionará como un **reconstructor inteligente de sentencias**.

---

# 1. Entrada

El programa recibe tokens desordenados.

## Ejemplo

```txt
x 10 = IF > ( ) {
```

---

# 2. Proceso (Lógica del Sistema)

El sistema debe ejecutar las siguientes etapas:

---

## Paso 1: Clasificación de Tokens

El programa debe identificar el tipo de cada token.

### Tipos de tokens

| Tipo | Ejemplos |
|---|---|
| Palabras clave | `IF` |
| Identificadores | `x`, `y`, `variable` |
| Operadores | `=`, `>`, `<`, `>=` |
| Valores | `10`, `20`, `100` |
| Símbolos | `(` `)` `{` `}` |

---

## Paso 2: Reconstrucción Automática

El sistema debe intentar reorganizar los tokens para formar una estructura válida.

## Ejemplo

### Entrada

```txt
x 10 = IF > ( ) {
```

### Reconstrucción esperada

```txt
IF ( x > 10 ) { }
```

---

## Paso 3: Validación

El programa debe verificar:

- Orden lógico correcto
- Presencia de elementos obligatorios
- Balance de paréntesis
- Balance de llaves
- Integridad de la condición

---

## Paso 4: Detección de Errores

El sistema debe detectar problemas sintácticos.

## Ejemplos de errores

- Falta identificador
- Falta operador
- Falta valor
- Condición incompleta
- Falta `(`
- Falta `)`
- Falta `{`
- Falta `}`
- Estructura `IF` incompleta

---

## Paso 5: Sugerencias (Parte Clave del Proyecto)

El sistema debe sugerir posibles soluciones.

## Ejemplos

### Error

```txt
Error: falta identificador en la condición
```

### Sugerencia

```txt
Sugerencia: agregar variable antes del operador >
```

---

### Error

```txt
Error: falta bloque de cierre }
```

### Sugerencia

```txt
Sugerencia: agregar llave de cierre
```

---

# 3. Salida

---

## Caso Correcto

```txt
Sentencia reconstruida:
IF ( x > 10 ) { }

Estado: Válida
```

---

## Caso con Errores

```txt
Sentencia reconstruida parcial:
IF ( > 10 ) {

Estado: Inválida

Errores detectados:
- Falta identificador antes del operador >
- Falta cierre de bloque }

Sugerencias:
- Insertar variable (ej: x)
- Agregar }
```

---

# Reglas de la Sentencia (Simplificada)

La estructura válida base será:

```txt
IF ( IDENTIFICADOR OPERADOR VALOR ) { }
```

---

# Elementos Obligatorios

| Elemento | Obligatorio |
|---|---|
| `IF` | Sí |
| `(` | Sí |
| `)` | Sí |
| `{` | Sí |
| `}` | Sí |
| Identificador | Sí |
| Operador | Sí |
| Valor | Sí |

---

# Requisitos Técnicos

## Lenguaje

Libre.

### Recomendado

- Python

---

# Restricciones

No se permite:

- Librerías externas
- Regex avanzadas complejas
- Frameworks

---

# Herramientas Permitidas

El proyecto debe resolverse utilizando únicamente:

- Listas
- Strings
- Condicionales
- Ciclos
- Funciones básicas

---

# Producto a Entregar

## 1. Aplicación en Consola

La aplicación debe:

- Recibir tokens desordenados
- Intentar reconstruir la sentencia
- Detectar errores
- Mostrar sugerencias

---

## 2. Documento `.txt`

El documento debe incluir:

---

## a. Explicación del Algoritmo

Explicar:

- Cómo se clasifican los tokens
- Cómo se ordenan
- Cómo se reconstruye la sentencia
- Cómo se detectan errores
- Cómo se generan sugerencias

---

## b. Reglas Implementadas

Describir todas las validaciones usadas por el sistema.

---

## c. Ejemplos de Ejecución

---

### Ejemplo 1

#### Entrada

```txt
x 10 = IF > ( ) {
```

#### Salida

```txt
Error: falta identificador
Sugerencia: agregar variable
```

---

### Ejemplo 2

#### Entrada

```txt
IF x > 10 ) {
```

#### Salida

```txt
Error: falta (
Sugerencia: agregar paréntesis de apertura
```

---

### Ejemplo 3

#### Entrada

```txt
IF ( x > 10 ) {
```

#### Salida

```txt
Error: falta }
Sugerencia: agregar llave de cierre
```