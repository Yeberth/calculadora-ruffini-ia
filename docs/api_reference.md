# Referencia de la API

La aplicación expone una API HTTP en el mismo servidor Flask que sirve la interfaz.

- **URL local:** `http://localhost:5000`
- **Formato de entrada:** JSON para las rutas `POST`.
- **Formato de respuesta:** JSON, excepto la descarga PDF.
- **Versión:** no hay prefijo ni encabezado de versión implementado actualmente.

## Rutas

| Método | Ruta | Descripción |
|---|---|---|
| `GET` | `/` | Interfaz web |
| `POST` | `/calculate` | Calcula una división de Ruffini |
| `POST` | `/validate` | Valida y analiza polinomios reales |
| `GET` | `/examples` | Devuelve ejemplos predefinidos |
| `POST` | `/export/pdf` | Genera y descarga un PDF |
| `POST` | `/wolfram` | Consulta Wolfram Alpha |
| `POST` | `/ai-tutor` | Responde preguntas frecuentes sobre Ruffini |

## `POST /calculate`

Divide el polinomio por `(x - root)`. El grado máximo permitido es 100.

**Solicitud:**

```json
{
  "polynomial": "x^3 + 2x^2 - 5x + 6",
  "root": 2
}
```

`root` puede ser un número real JSON o una cadena con un valor complejo. Los coeficientes complejos se escriben usando `i`.

```json
{
  "polynomial": "(2+3i)x^2 + (-1+i)x + 4",
  "root": "1+i"
}
```

**Respuesta correcta (`200`):**

```json
{
  "success": true,
  "polynomial": "x^3 + 2x^2 - 5x + 6",
  "root": 2.0,
  "coefficients": [1.0, 2.0, -5.0, 6.0],
  "quotient_coefficients": [1.0, 4.0, 3.0],
  "quotient": "x^2 + 4x + 3",
  "remainder": 12.0,
  "steps": [
    {
      "step": 0,
      "description": "Coeficientes del polinomio original",
      "row1": [1.0, 2.0, -5.0, 6.0],
      "row2": [0.0, 0.0, 0.0, 0.0],
      "row3": [1.0]
    }
  ],
  "ai_explanation": "Explicación paso a paso del cálculo..."
}
```

`steps` contiene una entrada inicial y una por cada operación. En cálculos complejos, los valores complejos se serializan como texto usando `i`.

Si el cuerpo JSON está vacío, el polinomio está vacío o la raíz no es un número finito, la ruta devuelve `400`. Un polinomio con sintaxis inválida devuelve `200` con `success: false` y los campos `error` y `ai_help`.

**Ejemplo cURL:**

```bash
curl -X POST http://localhost:5000/calculate \
  -H "Content-Type: application/json" \
  -d '{"polynomial":"x^3 + 2x^2 - 5x + 6","root":2}'
```

## `POST /validate`

Valida la sintaxis y devuelve información y análisis de un polinomio real.

**Solicitud:**

```json
{
  "polynomial": "x^3 + 2x^2 - 5x + 6"
}
```

**Respuesta válida (`200`):**

```json
{
  "valid": true,
  "polynomial": "x^3 + 2x^2 - 5x + 6",
  "coefficients": [1.0, 2.0, -5.0, 6.0],
  "analysis": "Análisis del polinomio...",
  "degree": 3,
  "formatted": "x^3 + 2x^2 - 5x + 6"
}
```

Para polinomios inválidos devuelve `valid: false`, `error` y `suggestions`. Esta ruta genera su análisis para coeficientes reales; para calcular polinomios con coeficientes complejos, usa `/calculate`.

## `GET /examples`

Devuelve directamente una lista JSON de ejemplos. Cada elemento contiene `title`, `polynomial`, `root`, `description` y `difficulty`.

## `POST /export/pdf`

Genera un PDF con el cálculo y sus pasos.

**Solicitud:**

```json
{
  "polynomial": "x^3 - 6x^2 + 11x - 6",
  "root": 1
}
```

En caso de éxito, la respuesta es un archivo `application/pdf` llamado `resultado-ruffini.pdf`. Si faltan los datos o el cálculo no es válido, devuelve `400` con un objeto JSON que contiene `success: false` y `error`.

## `POST /wolfram`

Consulta Wolfram Alpha. Requiere que el servidor tenga configurada la variable de entorno `WOLFRAM_APP_ID`.

**Solicitud:**

```json
{
  "query": "factor x^3 - 6x^2 + 11x - 6"
}
```

**Respuesta (`200`):**

```json
{
  "success": true,
  "language": "es",
  "pods": [
    {
      "title": "Factorización",
      "text": "..."
    }
  ]
}
```

La localización al español es parcial: se traducen algunos títulos y términos frecuentes, no todo el contenido proporcionado por Wolfram.

- `400`: consulta vacía.
- `503`: `WOLFRAM_APP_ID` no configurado.
- `502`: error al consultar el servicio externo.

## `POST /ai-tutor`

Devuelve una respuesta preparada para preguntas frecuentes sobre Ruffini. No usa un modelo externo; las respuestas se seleccionan localmente mediante palabras clave.

**Solicitud:**

```json
{
  "question": "¿Qué es el método de Ruffini?",
  "context": {}
}
```

`context` puede incluir información adicional, aunque las respuestas actuales se seleccionan según `question`.

**Respuesta:**

```json
{
  "success": true,
  "response": "Explicación sobre el método de Ruffini...",
  "type": "tutor_help"
}
```

## Notas

- La API no implementa autenticación ni límites de solicitudes.
- Los errores y sus códigos HTTP dependen de cada ruta; no todas usan el mismo formato.
- La interfaz y la API se sirven desde el mismo origen, por lo que las solicitudes de frontend no necesitan una URL distinta.
