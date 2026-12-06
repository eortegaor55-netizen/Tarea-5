""" Módulo de matemáticas que implementa las funciones area_circulo
perímetro_circulo, es_primo y factorial..
Autora: Estefani Ortega
Fecha: 05/12/2026
Descripción: Módulo de práctica de la materia de fundamentos de programación."""

#funcion para calcular el perímetro de un círculo
PI = 3.141592653589793
def perimetro_circulo(radio: float) -> float:
    """Calcula el perímetro de un círculo dado su radio."""
    return 2 * PI * radio
assert perimetro_circulo(5) == 31.41592653589793

#Funcion para calcular el área de un círculo
PI = 3.141592653589793
def area_circulo(radio: float) -> float:
    """Calcula el área de un círculo dado su radio."""
    return  PI * radio ** 2
assert area_circulo(5) == 78.53981633974483

#Funcion para verificar si un número es primo
def es_primo(n: int) -> bool:
    """Verifica si un número es primo."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

assert es_primo(7) == True
assert es_primo(8) == False

#Funcion para calcular el factorial de un número
def factorial(n: int) -> int:
    """Calcula el factorial de un número."""
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)
assert factorial(5) == 120
assert factorial(0) == 1

if __name__ == "__main__":
    # Pruebas de las funciones
    print("Perímetro de un círculo con radio 5:", perimetro_circulo(5))
    print("Área de un círculo con radio 5:", area_circulo(5))
    print("¿Es 7 primo?", es_primo(7))
    print("¿Es 8 primo?", es_primo(8))
    print("Factorial de 5:", factorial(5))
    print("Factorial de 0:", factorial(0))