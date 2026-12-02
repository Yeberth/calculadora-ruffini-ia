"""
Calculadora de Ruffini con integración de IA
Implementa el método de Ruffini para división polinómica con explicaciones detalladas
"""

import json
from typing import List, Tuple, Dict, Any
import re
import math

class RuffiniCalculator:
    """
    Calculadora que implementa el método de Ruffini para división polinómica
    """
    
    def __init__(self):
        self.steps = []  # Para almacenar pasos del proceso
        self.explanation = []  # Para explicaciones de IA

    @staticmethod
    def _clean_number(value: Any) -> Any:
        if isinstance(value, complex):
            if not math.isfinite(value.real) or not math.isfinite(value.imag):
                raise ValueError("Los coeficientes y raíces deben ser números finitos")
            real = 0.0 if abs(value.real) < 1e-10 else value.real
            imag = 0.0 if abs(value.imag) < 1e-10 else value.imag
            real = float(round(real)) if abs(real - round(real)) < 1e-10 else real
            imag = float(round(imag)) if abs(imag - round(imag)) < 1e-10 else imag
            return complex(real, imag)

        if not isinstance(value, (int, float)) or not math.isfinite(float(value)):
            raise ValueError("Los coeficientes y raíces deben ser números finitos")
        value = float(value)
        if abs(value) < 1e-10:
            return 0.0
        if abs(value - round(value)) < 1e-10:
            return float(round(value))
        return value

    @staticmethod
    def _parse_scalar(text: str) -> complex:
        text = text.strip().replace('i', 'j')
        if not text:
            return complex(1, 0)
        if text in ('j', '+j'):
            return complex(0, 1)
        if text == '-j':
            return complex(0, -1)
        try:
            if text.startswith('(') and text.endswith(')'):
                text = text[1:-1]
            value = complex(text)
            return value
        except (TypeError, ValueError):
            raise ValueError(f"Coeficiente inválido: {text}")
        
    def parse_polynomial(self, poly_str: str) -> List[float]:
        """
        Convierte una cadena de polinomio en lista de coeficientes
        Ejemplo: "x^3 + 2x^2 - 5x + 6" -> [1, 2, -5, 6]
        """
        if not isinstance(poly_str, str) or not poly_str.strip():
            raise ValueError("El polinomio no puede estar vacío")

        normalized = poly_str.strip().lower().replace('−', '-').replace(' ', '')
        normalized = normalized.replace('*', '')
        if not re.fullmatch(r'[0-9x+\-.^()ij]+', normalized):
            raise ValueError("El polinomio contiene caracteres inválidos")

        if normalized[0] not in '+-':
            normalized = '+' + normalized

        term_matches = re.findall(r'[+-](?:\([^)]*\)(?:x(?:\^\d+)?)?|[^+-]+)', normalized)
        if not term_matches:
            raise ValueError("El polinomio no tiene términos válidos")

        degree_coefficients: Dict[int, complex] = {}
        number_pattern = r'(?:\d+(?:\.\d*)?|\.\d+)'
        scalar_pattern = rf'(?:\({number_pattern}[+-]{number_pattern}i\)|{number_pattern}?i?|{number_pattern})'

        for term in term_matches:
            sign = -1.0 if term[0] == '-' else 1.0
            body = term[1:]
            if not body:
                raise ValueError("Hay un signo sin término asociado")

            if 'x' not in body:
                if not re.fullmatch(rf'\(?{number_pattern}(?:[+-]{number_pattern}i)?\)?|(?:i|{number_pattern}i)', body):
                    raise ValueError(f"Término constante inválido: {body}")
                constant = sign * self._parse_scalar(body)
                degree_coefficients[0] = degree_coefficients.get(0, 0.0) + constant
                continue

            match = re.fullmatch(r'(.+)?x(?:\^(\d+))?', body)
            if not match:
                raise ValueError(f"Término inválido: {body}")

            coefficient_text, degree_text = match.groups()
            coefficient = self._parse_scalar(coefficient_text) if coefficient_text else complex(1, 0)
            degree = int(degree_text) if degree_text else 1
            if degree > 100:
                raise ValueError("El grado máximo permitido es 100")

            coefficient *= sign
            degree_coefficients[degree] = degree_coefficients.get(degree, 0.0) + coefficient

        if not degree_coefficients:
            raise ValueError("El polinomio no tiene términos válidos")

        max_degree = max(degree_coefficients)
        coefficients = [
            self._clean_number(degree_coefficients.get(degree, 0.0))
            for degree in range(max_degree, -1, -1)
        ]

        if all(coefficient == 0 for coefficient in coefficients):
            raise ValueError("El polinomio no puede ser cero")
        while len(coefficients) > 1 and coefficients[0] == 0:
            coefficients.pop(0)
        return coefficients
    
    def ruffini_division(self, coefficients: List[float], root: float) -> Tuple[List[float], float]:
        """
        Realiza la división de Ruffini
        
        Args:
            coefficients: Lista de coeficientes del polinomio
            root: Valor por el que se divide (x - root)
            
        Returns:
            Tupla con (coeficientes del cociente, resto)
        """
        if not coefficients:
            raise ValueError("Se requiere al menos un coeficiente")
        if isinstance(root, str):
            root = complex(root.strip().replace('i', 'j'))
        if isinstance(root, complex):
            if not math.isfinite(root.real) or not math.isfinite(root.imag):
                raise ValueError("La raíz debe ser un número finita")
        elif not math.isfinite(float(root)):
            raise ValueError("La raíz debe ser un número finito")
        root = self._clean_number(root)
        coefficients = [self._clean_number(coefficient) for coefficient in coefficients]

        self.steps = []
        n = len(coefficients)
        
        # Primera fila: coeficientes originales
        self.steps.append({
            'step': 0,
            'description': 'Coeficientes del polinomio original',
            'row1': coefficients.copy(),
            'row2': [0] * n,
            'row3': [coefficients[0]]
        })
        
        result = [coefficients[0]]  # El primer coeficiente se copia
        
        for i in range(1, n):
            # Multiplicar el resultado anterior por la raíz
            product = self._clean_number(result[i-1] * root)
            
            # Sumar al coeficiente actual
            new_coef = self._clean_number(coefficients[i] + product)
            result.append(new_coef)
            
            # Guardar paso
            row2 = [0] * n
            row2[i] = product
            
            self.steps.append({
                'step': i,
                'description': f'Paso {i}: Multiplicar {result[i-1]} × {root} = {product}, luego sumar {coefficients[i]} + {product} = {new_coef}',
                'row1': coefficients.copy(),
                'row2': row2,
                'row3': result.copy()
            })
        
        # El último elemento es el resto
        remainder = result[-1]
        quotient = result[:-1]
        
        return quotient, remainder
    
    def format_polynomial(self, coefficients: List[float]) -> str:
        """
        Convierte lista de coeficientes a representación polinómica
        """
        if not coefficients:
            return "0"
        
        terms = []
        degree = len(coefficients) - 1
        
        for i, coef in enumerate(coefficients):
            if coef == 0:
                continue
                
            current_degree = degree - i
            
            is_complex = isinstance(coef, complex) and abs(coef.imag) > 1e-10
            if is_complex:
                coef_str = f"({self._format_complex(coef)})"
            elif isinstance(coef, complex) and coef.real == 1 and current_degree > 0:
                coef_str = ""
            elif isinstance(coef, complex) and coef.real == -1 and current_degree > 0:
                coef_str = "-"
            elif isinstance(coef, complex):
                coef_str = str(int(coef.real) if coef.real.is_integer() else coef.real)
            elif coef == 1 and current_degree > 0:
                coef_str = ""
            elif coef == -1 and current_degree > 0:
                coef_str = "-"
            else:
                coef_str = str(int(coef) if coef.is_integer() else coef)
            
            # Formato de la variable
            if current_degree == 0:
                term = coef_str if coef_str != "" else "1"
            elif current_degree == 1:
                term = f"{coef_str}x"
            else:
                term = f"{coef_str}x^{current_degree}"
            
            terms.append(term)
        
        if not terms:
            return "0"
        
        # Unir términos con signos apropiados
        result = terms[0]
        for term in terms[1:]:
            if term.startswith('-'):
                result += f" - {term[1:]}"
            else:
                result += f" + {term}"
        
        return result

    @staticmethod
    def _format_complex(value: complex) -> str:
        real = int(value.real) if abs(value.real - round(value.real)) < 1e-10 else value.real
        imag = int(value.imag) if abs(value.imag - round(value.imag)) < 1e-10 else value.imag
        if imag > 0:
            return f"{real}+{imag}i" if imag != 1 else f"{real}+i"
        if imag < 0:
            imag_text = abs(imag)
            return f"{real}-{imag_text}i" if imag_text != 1 else f"{real}-i"
        return str(real)
    
    def generate_ai_explanation(self, polynomial: str, root: float, quotient: List[float], remainder: float) -> str:
        """
        Genera explicación detallada del proceso usando IA
        """
        explanation = f"""
🤖 EXPLICACIÓN CON IA - MÉTODO DE RUFFINI

📊 PROBLEMA:
Dividir el polinomio: {polynomial}
Entre: (x - {root})

🔍 PROCESO PASO A PASO:

El método de Ruffini es una forma simplificada de la división polinómica.
Se utiliza específicamente para dividir un polinomio entre un binomio de la forma (x - a).

📋 PASOS REALIZADOS:
"""
        
        for i, step in enumerate(self.steps):
            explanation += f"\n{step['step']}. {step['description']}"
            explanation += f"\n   Fila 1: {step['row1']}"
            explanation += f"\n   Fila 2: {step['row2']}"
            explanation += f"\n   Resultado: {step['row3']}\n"
        
        quotient_poly = self.format_polynomial(quotient)
        
        explanation += f"""
✅ RESULTADO FINAL:
• Cociente: {quotient_poly}
• Resto: {remainder}

🎯 VERIFICACIÓN:
El resultado se puede verificar con: ({quotient_poly}) × (x - {root}) + {remainder}

💡 INTERPRETACIÓN:
"""
        
        if remainder == 0:
            explanation += f"Como el resto es 0, (x - {root}) es un factor del polinomio original."
        else:
            explanation += f"Como el resto es {remainder} ≠ 0, (x - {root}) no es un factor exacto del polinomio."
        
        return explanation
    
    def calculate(self, polynomial_str: str, root: float) -> Dict[str, Any]:
        """
        Función principal que realiza el cálculo completo
        """
        try:
            # Parsear el polinomio
            coefficients = self.parse_polynomial(polynomial_str)
            
            # Realizar división de Ruffini
            quotient, remainder = self.ruffini_division(coefficients, root)
            
            # Formatear resultado
            quotient_str = self.format_polynomial(quotient)
            
            # Generar explicación con IA
            explanation = self.generate_ai_explanation(
                polynomial_str, root, quotient, remainder
            )

            def json_value(value):
                if isinstance(value, str):
                    try:
                        parsed = complex(value.strip().replace('i', 'j'))
                        if abs(parsed.imag) < 1e-10:
                            return self._clean_number(parsed.real)
                        return self._format_complex(parsed)
                    except (TypeError, ValueError):
                        return value
                if isinstance(value, complex):
                    if abs(value.imag) < 1e-10:
                        return self._clean_number(value.real)
                    return self._format_complex(value)
                return self._clean_number(value)

            serial_steps = []
            for step in self.steps:
                serial_steps.append({
                    'step': step['step'],
                    'description': step['description'].replace('j', 'i'),
                    'row1': [json_value(value) for value in step['row1']],
                    'row2': [json_value(value) for value in step['row2']],
                    'row3': [json_value(value) for value in step['row3']]
                })
            
            return {
                'success': True,
                'polynomial': polynomial_str,
                'root': json_value(root),
                'coefficients': [json_value(value) for value in coefficients],
                'quotient_coefficients': [json_value(value) for value in quotient],
                'quotient': quotient_str,
                'remainder': json_value(remainder),
                'steps': serial_steps,
                'ai_explanation': explanation.replace('j', 'i')
            }
            
        except Exception as e:
            return {
                'success': False,
                'error': str(e),
                'ai_help': self.generate_error_help(str(e))
            }
    
    def generate_error_help(self, error: str) -> str:
        """
        Genera ayuda con IA para errores comunes
        """
        return f"""
🤖 AYUDA DE IA - ERROR DETECTADO

❌ Error: {error}

💡 SUGERENCIAS:
• Verifica que el polinomio esté en formato correcto (ej: x^3 + 2x^2 - 5x + 6)
• Asegúrate de usar ^ para exponentes
• Los coeficientes negativos deben incluir el signo -
• Usa * para multiplicación explícita si es necesario

📝 EJEMPLOS VÁLIDOS:
• x^3 + 2x^2 - 5x + 6
• 2x^2 - 3x + 1
• x^4 - 1
• 3x + 5

¿Necesitas más ayuda? Revisa la documentación o prueba con un ejemplo más simple.
"""

# Función de utilidad para usar desde línea de comandos
def main():
    """
    Función principal para uso desde línea de comandos
    """
    print("🧮 Calculadora de Ruffini con IA")
    print("=" * 40)
    
    calculator = RuffiniCalculator()
    
    while True:
        print("\n📝 Ingresa el polinomio (o 'salir' para terminar):")
        polynomial = input("Polinomio: ").strip()
        
        if polynomial.lower() in ['salir', 'exit', 'quit']:
            print("¡Hasta luego! 👋")
            break
        
        try:
            root = float(input("Raíz (valor de a en x-a): "))
            
            result = calculator.calculate(polynomial, root)
            
            if result['success']:
                print(f"\n✅ Resultado:")
                print(f"Cociente: {result['quotient']}")
                print(f"Resto: {result['remainder']}")
                print(f"\n{result['ai_explanation']}")
            else:
                print(f"\n❌ Error: {result['error']}")
                print(result['ai_help'])
                
        except ValueError:
            print("❌ Error: Por favor ingresa un número válido para la raíz")
        except KeyboardInterrupt:
            print("\n\n¡Hasta luego! 👋")
            break

if __name__ == "__main__":
    main()
