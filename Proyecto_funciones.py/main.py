""" Programa de importación de módulo matemáticas
Autora: Estefani Ortega
Fecha: 05/12/2026
Descripción: Programa importa las funciones del módulo matemáticas."""

import matematicas
def main():
    print("Ingrese un radio para calcular el perímetro y área de un círculo:")
    radio = float(input())
    print("Perímetro del círculo:", matematicas.perimetro_circulo(radio))
    print("Área del círculo:", matematicas.area_circulo(radio))

    print("\nIngrese un número para verificar si es primo:")
    numero_primo = int(input())
    if matematicas.es_primo(numero_primo):
        print(f"{numero_primo} es un número primo.")
    else:
        print(f"{numero_primo} no es un número primo.")

    print("\nIngrese un número para calcular su factorial:")
    numero_factorial = int(input())
    print(f"El factorial de {numero_factorial} es: {matematicas.factorial(numero_factorial)}")

if __name__ == "__main__":
    main()


import validaciones

def main():
    print("Ingrese su edad para validar si puede votar:")
    edad = int(input())
    print(validaciones.edad_votar(edad))

    print("\nIngrese una cadena para verificar si es un palíndromo:")
    cadena = input()
    if validaciones.es_palindromo(cadena):
        print(f'"{cadena}" es un palíndromo.')
    else:
        print(f'"{cadena}" no es un palíndromo.')

    print("\nIngrese un correo electrónico para validar su formato:")
    email = input()
    if validaciones.es_email_valido(email):
        print(f'"{email}" es un correo electrónico válido.')
    else:
        print(f'"{email}" no es un correo electrónico válido.')
if __name__ == "__main__":
    main()