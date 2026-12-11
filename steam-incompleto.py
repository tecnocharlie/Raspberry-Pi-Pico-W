import   # ----- Importar módulo machine para control de hardware
import   # ----- Importar módulo time para retrasos

# Definir números de pines para TRIG y ECHO del sensor ultrasónico
TRIG = machine.Pin(, machine.Pin.)  # Pin TRIG como salida.---- Conectar al pin 3 y configurarlo como SALIDA
ECHO = machine.Pin(, machine.Pin.)  # Pin ECHO como entrada.--- Conectar al pin 4 y configurarlo como ENTRADA

def distance():
    # Función para calcular distancia en centímetros
    TRIG.low()  # Establecer TRIG en bajo
    time.sleep_us(2)  # Esperar 2 microsegundos
    TRIG.  # ------- Establecer TRIG en alto. 
    time.sleep_us(10)  # Esperar 10 microsegundos
    TRIG.  # ------- Establecer TRIG en bajo nuevamente. 

    # ---- Mientras el pin ECHO tenga valor 0, no hagas nada
    while ECHO.value() == :
        pass

    t1 = time.ticks_us()  # Registrar el tiempo (en microsegundos) cuando ECHO se pone en alto

    # ------ Mientras el pin ECHO tenga valor 1, no hagas nada
    while ECHO.value() == :
        pass

    t2 = time.ticks_us()  # Registrar el tiempo (en microsegundos) cuando ECHO se pone en bajo

    # ---- Calcular la duración del pin ECHO en alto
    t = 

    # Devolver la distancia calculada (usando la velocidad del sonido)
    x = t * 340 / (- * ------)  # Distancia en centímetros
    return x

# Bucle principal
while True:
    dis =   # ------- Llamar a la función distancia y tomar su resultado
    print(f"Distancia: {dis:.2f} cm")  # Imprimir distancia con dos decimales utilizando f-string
    time.sleep_ms(---)  # ------- Esperar 300 milisegundos antes de la siguiente medición