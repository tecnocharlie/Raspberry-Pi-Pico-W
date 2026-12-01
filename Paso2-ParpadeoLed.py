#Efecodes Raspberry Merry Christmas
#Paso 2
from picozero import LED, Button
import time

led1 = LED(15)
led2 = LED(14)
led3 = LED(13)
led4 = LED(12)
led5 = LED(11)
led6 = LED(10)
led7 = LED(9)
leds = [led1, led2, led3, led4, led5, led6, led7]

# Configuración del botón en el pin 16
boton = Button(16)

#variable que nos va a controlar los modos de iluminación
modo=0

#definimos una función para que subir un valor la variable modo
#cada vez que pulsemos el pulsador
def al_pulsar():
  global modo
  modo += 1
  if modo > 2:
    modo = 0

boton.when_pressed = al_pulsar

while True:
    
        if modo == 1:
            for led in leds:
                led.on()
            time.sleep(1)
            for led in leds:
                led.off()
            time.sleep(1)
        elif modo == 2:
            led1.on()
            time.sleep(0.1)
            led1.off()
            led2.on()
            time.sleep(0.1)
            led2.off()
            led3.on()
            time.sleep(0.1)
            led3.off()
            led4.on()
            time.sleep(0.1)
            led4.off()
            led5.on()
            time.sleep(0.1)
            led5.off()
            led6.on()
            time.sleep(0.1)
            led6.off()
            led7.on() 
            time.sleep(0.1)
            led7.off()            
        else:
            for led in leds:
                led.off()
    
