#Actividad 7. Encriptamos el mensaje con Código César
MORSE = {
    'A': '.-',   'B': '-...', 'C': '-.-.', 'D': '-..',  'E': '.',
    'F': '..-.', 'G': '--.',  'H': '....', 'I': '..',   'J': '.---',
    'K': '-.-',  'L': '.-..', 'M': '--',   'N': '-.',   'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.',  'S': '...',  'T': '-',
    'U': '..-',  'V': '...-', 'W': '.--',  'X': '-..-', 'Y': '-.--',
    'Z': '--..', '0': '-----','1': '.----','2': '..---','3': '...--',
    '4': '....-','5': '.....','6': '-....','7': '--...','8': '---..',
    '9': '----.'
}

ALFABETO = "ABCDEFGHIJKLMNOPQRSTUVWXYZ" #longitud 26

def cifrar_cesar(texto, desplazamiento):
    
    cifrado = ""
    
    for caracter in texto:
        if caracter in ALFABETO:
            posicion = (ALFABETO.index(caracter) + desplazamiento) % len(ALFABETO)
            cifrado += ALFABETO[posicion]
        else:
            cifrado += caracter
    
    return cifrado


def enviar_morse(palabra):
    
    resultado=""
    
    for caracter in palabra:
        if caracter in MORSE:
            resultado += MORSE[caracter] + " "
        else:
            resultado += "?" + " "
        
    print(f"El código Morse de la palabra cifrada '{palabra}' es: {resultado}")
    

while True:

    desplazamiento = int(input("Introduce un número entre 1 y 25: ")) #la longitud de ALFABETO es 26, si introducimos 26 no hay cifrado
    palabra = input("Introduce una palabra: ").upper()

    if palabra == "SALIR":
        print("Programa finalizado")
        break
    else:
        palabra_cifrada = cifrar_cesar(palabra,desplazamiento)
        enviar_morse(palabra_cifrada)
