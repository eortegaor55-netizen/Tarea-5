""" Programa de importación de módulos
Autora: Estefani Ortega
Fecha: 05/12/2026
Descripción: Programa que pide al usuario ingresar datos como fecha, dos cadenas, un texto 
y un nombre y llama a las funciones del módulo de utilidades, muestra los resultados formateados
y se repite hasta que el usuario ingrese la palabra salir."""

import utilidades

def main():
        print("\nIngrese una fecha en formato YYYY-MM-DD (o 'salir' para terminar):")
        fecha = input()
        if fecha.lower() == 'salir':
            print("Programa terminado.")
            return
        print("Fecha una semana después:", utilidades.fecha_semana_despues(fecha))
        print("Fecha un mes antes:", utilidades.fecha_mes_antes(fecha))

        print("\nIngrese dos cadenas de texto para comparar:")
        cadena1 = input("Cadena 1: ")
        cadena2 = input("Cadena 2: ")
        comparacion = utilidades.comparar_cadenas(cadena1, cadena2)
        print(f"¿Misma longitud? {comparacion[0]}, ¿Iguales? {comparacion[1]}, ¿Iguales ignorando mayúsculas? {comparacion[2]}")

        print("\nIngrese un texto y una palabra para contar cuántas veces aparece la palabra en el texto:")
        texto = input("Texto: ")
        palabra = input("Palabra: ")
        conteo = utilidades.contar_palabra(texto, palabra)
        print(f"La palabra '{palabra}' aparece {conteo} veces en el texto.")

        print("\nIngrese un nombre para convertirlo a mayúsculas:")
        nombre = input("Nombre: ")
        nombre = utilidades.convertir_nombre(nombre)
        print(f" El nombre en mayúsculas es: {nombre.upper()}")
    
if __name__ == "__main__":
    while True:
        main()