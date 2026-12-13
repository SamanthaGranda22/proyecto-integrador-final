"""Proyecto integrador de Lógica de Programación.
Autora: Samantha Granda. Modalidad individual.
"""

import secrets
import string

LONGITUD_MINIMA = 15
LONGITUD_MAXIMA = 64
GRUPOS = {
    "minúsculas": string.ascii_lowercase,
    "mayúsculas": string.ascii_uppercase,
    "números": string.digits,
    "símbolos": "!@#$%&*+-=?_",
}


def validar_configuracion(longitud, grupos):
    """Comprueba la longitud y los nombres de los grupos seleccionados."""
    if type(longitud) is not int:
        raise ValueError("La longitud debe ser un número entero.")
    if not LONGITUD_MINIMA <= longitud <= LONGITUD_MAXIMA:
        raise ValueError("Elige una longitud entre 15 y 64.")
    if not grupos:
        raise ValueError("Selecciona al menos un tipo de carácter.")
    for nombre in grupos:
        if nombre not in GRUPOS:
            raise ValueError("El tipo de carácter seleccionado no existe.")


def generar_contrasena(longitud, grupos):
    """Selecciona cada carácter del conjunto permitido con azar seguro."""
    validar_configuracion(longitud, grupos)
    caracteres = ""
    for nombre in dict.fromkeys(grupos):
        caracteres += GRUPOS[nombre]

    contrasena = ""
    # Cada posición usa una elección independiente de secrets.
    for _ in range(longitud):
        contrasena += secrets.choice(caracteres)
    return contrasena


def leer_si_no(pregunta):
    """Repite la pregunta hasta recibir una respuesta reconocida."""
    while True:
        respuesta = input(pregunta + " [s/n]: ").strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("Escribe s para sí o n para no.")


def solicitar_configuracion():
    """Corrige entradas inválidas antes de iniciar la generación."""
    while True:
        try:
            entrada = input("Longitud de 15 a 64 [Enter para 20]: ").strip()
            longitud = int(entrada or "20")
            if not LONGITUD_MINIMA <= longitud <= LONGITUD_MAXIMA:
                raise ValueError
        except ValueError:
            print("Introduce un número entero entre 15 y 64.")
            continue

        grupos = []
        for nombre in GRUPOS:
            if leer_si_no("¿Permitir " + nombre + "?"):
                grupos.append(nombre)
        if not grupos:
            print("Activa al menos un tipo. Vamos a configurar de nuevo.")
            continue
        return longitud, grupos


def main():
    print("GENERADOR SEGURO DE CONTRASEÑAS")
    print("Samantha Granda | Lógica de Programación")
    print("Los grupos seleccionados indican los caracteres permitidos.")
    print("Puedes seleccionar el resultado y copiarlo manualmente.")
    print("Evita reutilizarla. El texto puede permanecer en la terminal.")
    try:
        continuar = True
        while continuar:
            longitud, grupos = solicitar_configuracion()
            try:
                contrasena = generar_contrasena(longitud, grupos)
            except (OSError, RuntimeError):
                print("No se pudo obtener azar seguro. Intenta nuevamente.")
            else:
                print("\nContraseña generada: " + contrasena)
                # Quitar la referencia no borra el texto que ya muestra la terminal.
                contrasena = None
            continuar = leer_si_no("\n¿Quieres generar otra contraseña?")
        print("Programa finalizado.")
    except (EOFError, KeyboardInterrupt):
        print("\nPrograma finalizado.")


if __name__ == "__main__":
    main()
