# Calculadora de Ruffini con IA — v1.1

Aplicación web en Flask para dividir polinomios por binomios lineales con el método de Ruffini. Incluye una interfaz adaptable a móvil, explicación paso a paso, descarga en PDF y consultas opcionales a Wolfram Alpha.

> Las explicaciones y el tutor integrados se generan localmente mediante reglas y respuestas preparadas; no se conectan a un modelo generativo. Wolfram Alpha es una integración externa opcional.

## Funciones

- Cálculo de cociente, resto y pasos de Ruffini.
- Validación y ejemplos de polinomios.
- La API de cálculo admite coeficientes y raíces complejas con la unidad `i`.
- Exportación del cálculo a PDF.
- Temas claro y oscuro.
- Consultas opcionales a Wolfram Alpha. Se localizan al español algunos títulos y términos frecuentes; la traducción no es completa.
- API HTTP con respuestas JSON.

## Requisitos

- Python 3.8 o posterior.
- `pip`.

## Instalación y ejecución

```bash
git clone https://github.com/Yeberth/calculadora-ruffini-ia.git
cd calculadora-ruffini-ia
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Abre <http://localhost:5000>. En Windows, activa el entorno con `.venv\Scripts\activate`.

### Wolfram Alpha (opcional)

Configura tu propio App ID como variable de entorno antes de iniciar la aplicación:

```bash
export WOLFRAM_APP_ID="tu_app_id"
python app.py
```

Sin esta variable, la calculadora y las demás funciones siguen disponibles, pero el endpoint de Wolfram responde con `503`. No guardes el App ID en el código ni lo publiques.

La aplicación también reconoce `PORT` para cambiar el puerto y `FLASK_ENV=production` para desactivar el modo de depuración al ejecutarla con `python app.py`.

## Uso

Escribe un polinomio, por ejemplo `x^3 + 2x^2 - 5x + 6`, y la raíz correspondiente al divisor `(x - a)`. Para dividir por `(x - 2)`, ingresa `2`; para `(x + 3)`, ingresa `-3`. Los exponentes se escriben con `^`. El grado máximo permitido es 100.

La ruta `/calculate` de la API admite números complejos escritos con `i`, por ejemplo:

```text
Polinomio: (2+3i)x^2 + (-1+i)x + 4
Raíz:      1+i
```

La raíz compleja se envía como texto en la API. La visualización de la tabla web está pensada para cálculos reales. La interfaz incluye un botón para exportar cálculos a PDF y un campo separado para consultas a Wolfram Alpha.

## API

La API se ejecuta en el mismo servidor. Entre sus rutas están `POST /calculate`, `POST /validate`, `GET /examples`, `POST /export/pdf`, `POST /wolfram` y `POST /ai-tutor`.

Consulta [la referencia de la API](docs/api_reference.md) para cuerpos, respuestas y códigos HTTP. Para instrucciones de la interfaz, consulta la [guía de usuario](docs/guia_usuario.md).

## Uso desde terminal y ejemplos

El calculador también puede ejecutarse de forma interactiva:

```bash
python src/ruffini_calculator.py
```

Para recorrer los ejemplos:

```bash
python examples/ejemplos_practicos.py --todos
python examples/ejemplos_practicos.py --interactivo
```

## Pruebas

```bash
python -m unittest discover -s tests -v
```

## Estructura

```text
app.py                      Servidor Flask y rutas de la API
src/ruffini_calculator.py   Algoritmo, parser y explicación del cálculo
templates/index.html        Interfaz web
static/css/styles.css       Estilos y temas
static/js/app.js            Interacciones del frontend
docs/                       Guía de usuario, API y teoría matemática
examples/                   Ejemplos de terminal
tests/                      Pruebas automatizadas
```

## Documentación

- [Guía de usuario](docs/guia_usuario.md)
- [Referencia de API](docs/api_reference.md)
- [Teoría matemática](docs/teoria_matematica.md)
