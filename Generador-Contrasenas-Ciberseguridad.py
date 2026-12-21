# =========================================================
# PROYECTO INTEGRADOR: El impacto de las nuevas tecnologías en la sociedad
# SUBPROYECTO: Generador Seguro de Contraseñas
# MATERIA: Lógica de Programación
# CARRERA: Ingeniería en Ciberseguridad
# ESTUDIANTE: CORAL CHAVEZ CARLOS RAUL
# DOCENTE: ESTEFANIA VANESSA HEREDIA JIMENEZ
# FECHA: 20/12/2026
# =========================================================

import string
import secrets

def generar_contrasena(longitud, usar_mayusculas, usar_minusculas, usar_numeros, usar_especiales):
    """
    Genera una contraseña segura utilizando el módulo secrets (CSPRNG).
    Cumple con las reglas de negocio de la Actividad 1.
    """
    # 1. Construir conjuntos de caracteres (Estructura condicional)
    conjuntos = []
    if usar_mayusculas: conjuntos.append(string.ascii_uppercase)
    if usar_minusculas: conjuntos.append(string.ascii_lowercase)
    if usar_numeros: conjuntos.append(string.digits)
    if usar_especiales: conjuntos.append(string.punctuation)

    # Validación lógica de entrada
    if not conjuntos:
        return "Error: No se seleccionó ningún tipo de carácter."
    
    if longitud < len(conjuntos):
        return "Error: La longitud es demasiado corta para incluir todas las categorías."

    # 2. Asegurar al menos un carácter de cada categoría (Innovación/Ciberseguridad)
    contrasena_lista = []
    for conjunto in conjuntos:
        contrasena_lista.append(secrets.choice(conjunto))

    # 3. Completar el resto de la longitud con caracteres aleatorios
    todos_los_caracteres = "".join(conjuntos)
    for _ in range(longitud - len(conjuntos)):
        contrasena_lista.append(secrets.choice(todos_los_caracteres))

    # 4. Mezclar los caracteres (para evitar patrones predecibles)
    rng = secrets.SystemRandom()
    rng.shuffle(contrasena_lista)

    return "".join(contrasena_lista)

def main():
    print("=========================================")
    print("  GENERADOR SEGURO DE CONTRASEÑAS 2.0")
    print("=========================================")
    
    # Bucle principal del programa
    while True:
        print("\n--- Nueva Generación ---")
        
        # Validación de longitud (Bucle y Condicional)
        while True:
            try:
                longitud = int(input("Longitud (8-64): "))
                if 8 <= longitud <= 64:
                    break
                print("Error: La longitud debe estar entre 8 y 64.")
            except ValueError:
                print("Error: Ingresa un número entero.")

        # Solicitud de opciones (Booleanos)
        mayus = input("¿Mayúsculas? (s/n): ").lower() == 's'
        minus = input("¿Minúsculas? (s/n): ").lower() == 's'
        nums = input("¿Números? (s/n): ").lower() == 's'
        especiales = input("¿Especiales? (s/n): ").lower() == 's'

        # Llamada a la función
        resultado = generar_contrasena(longitud, mayus, minus, nums, especiales)
        print(f"\n✅ Contraseña generada: {resultado}")
        
        # Condicional para salir del bucle
        opcion = input("\n¿Generar otra contraseña? (s/n): ").lower()
        if opcion != 's':
            print("Saliendo del programa. ¡Mantén tus cuentas seguras!")
            break

if __name__ == "__main__":
    main()
