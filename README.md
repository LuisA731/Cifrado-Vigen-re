# Cifrado Vigenère - Programa en Python

## Descripción

Este programa implementa el cifrado y descifrado de textos utilizando el método de Vigenère, un cifrado polialfabético que utiliza una palabra clave para desplazar cada letra del mensaje original de manera diferente. El programa ofrece una interfaz de línea de comandos simple e intuitiva.

## Características

- Cifrado de mensajes usando cualquier palabra como clave
- Descifrado de mensajes utilizando la clave correspondiente
- Preservación de espacios y signos de puntuación
- Interfaz de menú interactivo
- Conversión automática a mayúsculas
- Manejo cíclico de la clave

## Requisitos del Sistema

- Python 3.x
- No requiere librerías externas adicionales

## Instalación

1. Descarga el archivo `vigenere.py`
2. Guarda el archivo en la ubicación deseada
3. Abre una terminal o línea de comandos en esa ubicación

## Uso del Programa

### Ejecución

```bash
python vigenere.py
```

### Menú Principal

Al ejecutar el programa, se mostrará el siguiente menú:

```
--- CIFRADO VIGENERE ---
1. Cifrar mensaje
2. Descifrar mensaje
3. Salir
Elige opcion (1-3):
```

### Para Cifrar un Mensaje

1. Selecciona la opción 1
2. Ingresa el mensaje que deseas cifrar
3. Ingresa la clave que deseas utilizar
4. El programa mostrará el resultado cifrado

Ejemplo:
```
Mensaje a cifrar: Hola Mundo
Clave: Python
Resultado: WMSQ XSKVW
```

### Para Descifrar un Mensaje

1. Selecciona la opción 2
2. Ingresa el mensaje cifrado
3. Ingresa la misma clave que se utilizó para cifrar
4. El programa mostrará el mensaje original

Ejemplo:
```
Mensaje a descifrar: WMSQ XSKVW
Clave: Python
Resultado: HOLA MUNDO
```

### Para Salir del Programa

- Selecciona la opción 3

## Funcionamiento Técnico

### Algoritmo de Cifrado

El cifrado Vigenère funciona mediante la siguiente fórmula:

```
Letra Cifrada = (Letra Original + Letra Clave) mod 26
```

Donde cada letra se convierte a un número (A=0, B=1, ..., Z=25) y la clave se repite cíclicamente hasta cubrir todo el mensaje.

### Algoritmo de Descifrado

El descifrado utiliza la operación inversa:

```
Letra Original = (Letra Cifrada - Letra Clave) mod 26
```

### Manejo de Caracteres

- Las letras se convierten automáticamente a mayúsculas
- Los espacios y signos de puntuación se mantienen sin cambios
- La clave puede contener solo letras

## Estructura del Código

El programa consta de tres funciones principales:

1. `cifrar_vigenere(texto, clave)`: Realiza el cifrado del mensaje
2. `descifrar_vigenere(texto_cifrado, clave)`: Realiza el descifrado
3. `main()`: Gestiona el menú interactivo y la interacción con el usuario

## Ejemplos Prácticos

### Ejemplo 1: Cifrado Básico
```
Entrada: Python es genial
Clave: PROGRAMACION
Resultado: FPUBQZ ES GEQRLZ
```

### Ejemplo 2: Con Espacios y Signos
```
Entrada: Hola, como estas?
Clave: CLAVE
Resultado: JSAN, GQVP IWVCS?
```

### Ejemplo 3: Clave Corta
```
Entrada: PROGRAMACION
Clave: AB
Resultado: PRPGRACIOOP
```

## Limitaciones

- Solo procesa letras del alfabeto inglés (A-Z)
- Las claves deben contener solo caracteres alfabéticos
- No se soportan caracteres acentuados o ñ (serán ignorados o tratados incorrectamente)

## Solución de Problemas

### Error: La clave no puede estar vacía
- Asegúrate de ingresar una clave válida con al menos un carácter

### Error: El resultado no tiene sentido al descifrar
- Verifica que estás usando la misma clave que se utilizó para cifrar
- Confirma que el mensaje cifrado está correctamente escrito

### Caracteres especiales no se procesan
- El programa está diseñado para trabajar solo con letras A-Z
- Los acentos y la ñ deben evitarse o convertirse manualmente



---

Para cualquier duda o sugerencia sobre el funcionamiento del programa, consulta la documentación o contacta al desarrollador.