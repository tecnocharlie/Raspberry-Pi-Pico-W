from picozero import LED, Button
import time

#indicamos los leds conectados a cada pin de Raspberry
led1 = LED(15)
led2 = LED(14)
led3 = LED(13)
led4 = LED(12)
led5 = LED(11)
led6 = LED(10)
led7 = LED(9)

# Configuración del botón en el pin 16
boton = Button(16)
#variable que nos va a controlar los modos de iluminación
modo=0

#definimos una función para que subir un valor la variable modo
#cada vez que pulsemos el pulsador
def al_pulsar():
  global modo
  modo += 1
  if modo > 5:
    modo = 0

#se llama a la función al_pulsar cada vez que presionamos el pulsador
boton.when_pressed = al_pulsar

while True:
  if modo == 1:
    led1.on()
    time.sleep(1)
    led1.off()
    time.sleep(1)
  else:
    led1.off()
