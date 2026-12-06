""" Módulo de validaciones puede votar, es palindormo o es email valido
Autora: Estefani Ortega
Fecha: 05/12/2026
Descripción: Módulo de práctica de la materia de fundamentos de programación."""

#funcion para validar si una persona tiene edad para votar
def edad_votar(edad: int) -> str:
    """Valida si una persona tiene edad para votar."""
    if edad >= 18:
        return "Tienes edad para votar"
    else:
        return "No tienes la edad para votar"
    
#funcion para validar si una cadena es palíndromo
def es_palindromo(cadena: str) -> bool:
    """Verifica si una cadena es un palíndromo."""
    cadena = cadena.lower().replace(" ", "")
    return cadena == cadena[::-1]

assert es_palindromo("Anita lava la tina") == True

#funcion para validar si un correo electrónico es válido
def es_email_valido(email: str) -> bool:
    """Verifica si un correo electrónico es válido."""
    correo = email.split("@")
    if len(correo) != 2:
        return False
    nombre, dominio = correo
    if not nombre or not dominio:
        return False
    return True

assert es_email_valido("usuario@dominio.com") == True
assert es_email_valido("usuario@") == False
assert es_email_valido("@dominio.com") == False