""" Módulo de utilidades para fechas, cadenas, contar palabras
y convertir a nombre a mayúsculas.
Autora: Estefani Ortega
Fecha: 05/12/2026
Descripción: Módulo de práctica de la materia de fundamentos de programación."""

#Función para devolver una fecha una semana despúes de la fecha ingresada
from datetime import datetime, timedelta

def fecha_semana_despues(fecha_str):
	"""Devuelve la fecha una semana después de YYYY-MM-DD ingresado"""
	fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
	return (fecha + timedelta(days=7)).isoformat()

assert fecha_semana_despues("2035-11-30") == "2035-12-07"

#Función para devolver una fecha un mes antes de la fecha ingresada
from calendar import monthrange

def fecha_mes_antes(fecha_str):
	"""Devuelve la fecha de un mes antes, ajustando al último día si es necesario."""
	fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
	anio, mes = fecha.year, fecha.month - 1
	if mes == 0:
		anio -= 1
		mes = 12
	dia = min(fecha.day, monthrange(anio, mes)[1])
	return fecha.replace(year=anio, month=mes, day=dia).isoformat()

assert fecha_mes_antes("2023-02-14") == "2023-01-14"

#Función para comparar cadenas
from typing import Tuple

def comparar_cadenas(cadena1, cadena2) -> Tuple[bool, bool, bool]:
	"""Compara dos cadenas y devuelve una tupla con tres valores booleanos:
	si tienen la misma longitud, si son iguales y si son iguales ignorando mayúsculas."""
	return (len(cadena1) == len(cadena2), cadena1 == cadena2, cadena1.lower() == cadena2.lower())

assert comparar_cadenas("Hola", "Hola") == (True, True, True)
assert comparar_cadenas("Mañana", "mañana") == (True, False, True)

#Función para contar palabras en una texto

from collections import Counter
def contar_palabra(texto:str, palabra:str) -> int:
	"""Cuenta cuántas veces aparece una palabra en un texto, ignorando mayúsculas."""
	palabras = texto.lower().split()
	contador = Counter(palabras)
	return contador[palabra.lower()]


#Función para convertir nombre a mayúsculas
def convertir_nombre(nombre:str):
	"""Convierte un nombre a mayúsculas."""
	return (nombre.upper())

assert convertir_nombre("Luis Martínez") == "LUIS MARTÍNEZ"