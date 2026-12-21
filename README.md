# Generador Seguro de Contraseñas 🔐

**Proyecto Integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas

**Subproyecto:** Generador Seguro de Contraseñas

**Integrante:** Carlos Raúl Coral Chávez
**Carrera:** Ingeniería en Ciberseguridad
**Materia:** Lógica de Programación - UIDE
**Docente:** Estefanía Vanessa Heredia Jiménez
**Fecha:** 20 de diciembre de 2026
**Período académico:** II-ENL-M-2026

## Objetivo del sistema

Desarrollar un generador de contraseñas criptográficamente seguras en Python, aplicando estructuras condicionales, repetitivas y buenas prácticas de programación segura mediante el módulo `secrets`.

## Descripción de funcionalidades

- Solicita al usuario la longitud de la contraseña, entre 8 y 64 caracteres.
- Permite seleccionar mayúsculas, minúsculas, números y caracteres especiales.
- Valida que la longitud sea un número entero dentro del rango permitido.
- Valida que se seleccione al menos un tipo de carácter.
- Genera al menos un carácter de cada categoría seleccionada.
- Completa la contraseña con caracteres aleatorios seguros.
- Mezcla los caracteres para evitar patrones predecibles.
- Permite generar otra contraseña o salir del programa.

## Relación con las unidades de la asignatura

- **Unidad 1:** Variables, tipos de datos y estructura general del algoritmo.
- **Unidad 2:** Estructuras condicionales (`if`) y repetitivas (`while`, `for`).
- **Unidad 3:** Modularidad mediante funciones (`generar_contrasena`, `main`).
- **Unidad 4:** Buenas prácticas de seguridad con `secrets` (CSPRNG) y control de versiones con GitHub.

## Contenido del repositorio

- `Generador-Contrasenas-Ciberseguridad.py`: código fuente del programa.
- `Diagrama de actividades.png`: diagrama de funcionalidad del sistema.
- `Diagrama de arquitectura.png`: diagrama de arquitectura en capas.
- `README.md`: descripción del proyecto.
