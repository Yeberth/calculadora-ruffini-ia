# Guía de usuario

La calculadora resuelve divisiones de polinomios por binomios de la forma `(x - a)` usando el método de Ruffini.

## Iniciar la aplicación

Desde la carpeta del proyecto, activa el entorno virtual, instala las dependencias y ejecuta:

```bash
python -m pip install -r requirements.txt
python app.py
```

Abre <http://localhost:5000> en el navegador.

## Resolver una división

1. Escribe el polinomio en el campo **Polinomio**. Usa `^` para los exponentes; por ejemplo, `x^3 + 2x^2 - 5x + 6`.
2. Escribe en **Raíz** el valor `a` del divisor `(x - a)`.
3. Pulsa **Calcular** para ver el cociente, el resto, la tabla de Ruffini y los pasos.

Ejemplos de raíz:

- Dividir por `(x - 2)`: escribe `2`.
- Dividir por `(x + 3)`: escribe `-3`.
- Dividir por `(x - 0.5)`: escribe `0.5`.

Se permiten términos ausentes, como `x^3 + 6`; el grado máximo permitido es 100.

### Números complejos en la API

La ruta `POST /calculate` admite `i` en coeficientes y raíces. Por ejemplo:

```text
Polinomio: (2+3i)x^2 + (-1+i)x + 4
Raíz:      1+i
```

Envía la raíz como texto JSON, como en `"root": "1+i"`. La tabla de la interfaz web está pensada para resultados reales.

## Otras funciones

### Cambiar tema

Usa el botón flotante de la esquina para alternar entre el tema claro y el oscuro. La selección se conserva en el navegador.

### Descargar PDF

Después de realizar un cálculo, pulsa el botón de exportación PDF para descargar el resultado y sus pasos.

### Consultar Wolfram Alpha

Escribe una consulta en la tarjeta de Wolfram Alpha y pulsa **Consultar**. Esta función requiere que el servidor tenga configurado `WOLFRAM_APP_ID`; sin él, la consulta no estará disponible. Algunos títulos y términos comunes se muestran en español, pero la traducción del contenido no es completa.

### Tutor y explicación del cálculo

La explicación del cálculo y las respuestas del tutor se generan localmente con contenido preparado y reglas sencillas; no dependen de una conexión a un modelo generativo. Wolfram Alpha es un servicio externo y opcional.

## Solución de problemas

- **El polinomio no es válido:** comprueba los signos, usa `^` para potencias y escribe la variable como `x`.
- **El resto no es cero:** la división puede tener resto; verifica que el signo de la raíz coincida con el divisor. Para `(x + 3)`, la raíz es `-3`.
- **Wolfram Alpha no responde:** comprueba que `WOLFRAM_APP_ID` esté configurado en el proceso del servidor y que haya conexión a Internet.
- **No se descarga el PDF:** realiza primero un cálculo válido y vuelve a pulsar el botón de exportación.

## Más información

- [Referencia de la API](api_reference.md)
- [Teoría matemática del método de Ruffini](teoria_matematica.md)
- [Ejemplos para terminal](../examples/ejemplos_practicos.py)
