def cifrar_vigenere(texto, clave):

    texto = texto.upper()
    clave = clave.upper()
    texto_cifrado = ""
    clave_idx = 0
    
    for caracter in texto:
        if caracter.isalpha():
            num_texto = ord(caracter) - ord('A')
            num_clave = ord(clave[clave_idx % len(clave)]) - ord('A')
            num_cifrado = (num_texto + num_clave) % 26
            texto_cifrado += chr(num_cifrado + ord('A'))
            clave_idx += 1
        else:
            texto_cifrado += caracter
    
    return texto_cifrado


def descifrar_vigenere(texto_cifrado, clave):
  
    texto_cifrado = texto_cifrado.upper()
    clave = clave.upper()
    texto_descifrado = ""
    clave_idx = 0
    
    for caracter in texto_cifrado:
        if caracter.isalpha():
            num_cifrado = ord(caracter) - ord('A')
            num_clave = ord(clave[clave_idx % len(clave)]) - ord('A')
            num_descifrado = (num_cifrado - num_clave) % 26
            texto_descifrado += chr(num_descifrado + ord('A'))
            clave_idx += 1
        else:
            texto_descifrado += caracter
    
    return texto_descifrado


def main():
    while True:
        print("\n--- CIFRADO VIGENÈRE ---")
        print("1. Cifrar mensaje")
        print("2. Descifrar mensaje")
        print("3. Salir")
        
        opcion = input("Elige opción (1-3): ")
        
        if opcion == "1":
            texto = input("Mensaje a cifrar: ")
            clave = input("Clave: ")
            resultado = cifrar_vigenere(texto, clave)
            print(f"Resultado: {resultado}")
            
        elif opcion == "2":
            texto = input("Mensaje a descifrar: ")
            clave = input("Clave: ")
            resultado = descifrar_vigenere(texto, clave)
            print(f"Resultado: {resultado}")
            
        elif opcion == "3":
            print("¡Hasta luego!")
            break
        else:
            print("Opción no válida")


if __name__ == "__main__":
    main()